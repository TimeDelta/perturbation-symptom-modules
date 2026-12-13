# Fix log: blocking findings applied to `settle_fixed_quantities_and_pools_2026-12-12.md` (12 December 2026)

Model: Fable 5.2 (`claude-fable-5-2`), named in the system prompt, checked at the first step. No fallback, no stopped
reply so far. This pass edits only the record (and its works table) and this log. No commits.

Findings to apply: mechanical B1; substance B1 to B5 (`.mech.md`, `.check.md`).

## Step 0 (start)
Read both checks in full. Next: read the record in full, then re-read the sources each finding involves.

## Step 1. Record read in full; sources re-read (saved copies)
- Record read, lines 1 to 1131.
- Re-read from the passes' saved pages (`<scratchpad>/fable_queue_1212/SETTLE-FIXED_pages/`, A; `CHECK-SETTLE-FIXED_pages/`, C):
  Huang and Ferrell 1996 (A:2a066b2cda4dab5c): "a highly conserved series of three protein kinases"; "The
  stimulus/response curve of the MAPK ... Hill coefficient of 4-5". A whole-cascade figure; no per-tier slope in the
  abstract. Goldbeter and Koshland 1981 (A:2c46241de0ba0caf): one modification cycle, theory.
  Leniger 2002 (A:0791c0b4faf6702d): sulthiame 1.0-1.5 mM, acetazolamide 0.5-1.0 mM, CA3 neurons, slices with
  4-aminopyridine. Leniger 2004 (A:6c49d396fed31f4f): topiramate 25-50 uM, 4-aminopyridine slice model, somata.
  Ohkuma and Poole 1978 (A:34b637a17f50c414) and Kazmi 2013 (A:6878c3d4e261a33e): no size of a pH rise at
  therapeutic exposure, no neurons.
  Avesar and Gulledge 2012 (A:6648e95f0510a168): as the record quotes. Ferezou et al. 2002 (C:66fd265cf0cef8f7,
  PMID 12196560, PMC6757992) and Puig and Gulledge 2011 (C:5be5cd300454d27f, PMID 22076606, PMC3282112): the check's
  quotations are in the abstracts as given.
  Wilson and Kawaguchi 1996 (A:batch1): "In vivo intracellular recordings ... neostriatal spiny cells"; the Down state
  "varied among neurons from -61 to -94 mV": one cell type, the more polarised of two states. Tripathy 2015
  (A:batch1): "experimental conditions ... can explain a substantial degree of the literature-reported biophysical
  variability observed within a neuron type"; "Using this normalized dataset ... cluster by biophysical properties
  into six to nine superclasses". The record's paraphrase "once recording conditions are accounted for" is fair; "six
  to nine sets of constants would cover the measured diversity" is not in the abstract.
- Code re-read: `linear_response_encoder.py` holds the "five reactions ..." sentence in the comment on the
  "limiting_step" option, unattributed; the owner's quoted words in that comment block are "min along the path ..."
  only. `brain_expression_weights.py`: w_k(g) = x_k(g) / (max_j x_j(g) + 1), a per-gene scale.
  `brain_expression_descriptors.py` line 71: "mge derived interneuron" and "cge derived interneurons" map to
  `cortical_interneuron`; excitatory types to `excitatory_neuron`.
- grep of `configs/` (this worktree, 12 December 2026): no file names sulthiame (either spelling) or acetazolamide;
  topiramate and zonisamide are named.

## Step 2. Routes tried for the cascade's per-tier slopes (finding B1 of the substance check)
- PubMed connector full text, PMC38339: "PMC sent no full text" (abstract only returned).
- Europe PMC `PMC38339/fullTextXML` through `experiments/read_public_page.py`: timed out at 21:04:21Z, answered 500 at
  21:05:31Z. Transient, not a refusal; to be requested again below.
Next: retry; then edit the record finding by finding.

## Step 3. Mechanical B1: fixed in the record
Section 5.2, inferred item 2: the sentence "five reactions each at 2 percent of capacity pass about 2 percent of the
flux" is now attributed to the encoder's comment on the "limiting_step" option (`linear_response_encoder.py`, line
342), with the statement that the comment attributes it to nobody and that it is not the owner's words. No message of
the owner holding the sentence was found in the repository (the mechanical check's search; not repeated beyond a
re-read of the comment block). The quotation's words are unchanged; its attribution changed.
- Scratch graph H read for B2 (12 December 2026; not v5, not a release): serotonin `MAM02897e` `binds` `GENE:HTR3A`,
  `GENE:HTR3B` and `GENE:HTR1A`, among 16 receptor genes. Whether the two routes reach `VM_c` with opposite signs was
  not traced.
Next: substance B1 (cascade figure).

## Step 4. Substance B1 (cascade figure): fixed in the record
- 6.1: the cascade row is now "One covalent-modification step", with no measured per-step slope and Goldbeter and
  Koshland's theory; Huang and Ferrell's 4 to 5 moved to 6.2 as a system slope over three tiers, with three more
  phrases quoted from the same saved abstract (A:2a066b2cda4dab5c), each checked against it by eye.
- 6.3 item 1: cascade entry removed from the sourced edge slopes; O3's finding kept on the Hill coefficients 3.0 and
  3.4. Item 5: "about 5" withdrawn; no per-edge figure for regulatory edges; the 125 stated; the cube root given as
  arithmetic only.
- "Not settled", O-20b (bound of 5 and option (iii) withdrawn, framed as history with the date), O-20e, section 7's
  single-source line and section 0's Q20 row changed to match.
- Ferrell and Ha 2014 (B:d4daa6456ebdc345) re-read: its abstract is about ultrasensitive responses being commonplace
  and zero-order ultrasensitivity; it gives no per-step number. Kept on the one-step row for what it says.
- Answered, not fixed: the per-tier Hill coefficients. Full text not obtained by two routes (step 2); the record now
  says so. The check's other suggestion (Ferrell's later account of how steepness accumulates) was not read.

## Step 5. Substance B2 (sign part of A4): fixed in the record
- 5.1: new measured bullet for Ferezou et al. 2002 and Puig and Gulledge 2011 (quotations from C:66fd265cf0cef8f7 and
  C:5be5cd300454d27f, compared with the saved abstracts); the H paragraph gains serotonin's `binds` edges to
  `GENE:HTR3A` and `GENE:HTR3B`; inferred items 2 and 3 rewritten (item 3's first wording kept as dated history).
- 5.3, O-7e, O-7f and section 0's Q7 row restated: live between classes for at least one sourced case, not searched
  further; limits stated (subset of the class, abstracts, route count on v5 owed).
- Works table: rows for Ferezou 2002 and Puig 2011 added, with prefix C for the check's folder (PMCIDs from the saved
  Europe PMC records: PMC6757992, PMC3282112). Licences and bib entries are Opus work, not done.
- Answered, not fixed: no further search for between-class cases was made in this fix; the candidates the check
  names are listed in the record as not tried. A search is a pass of its own, and the finding asks for the restating.
Next: B3 (pH).

## Step 6. Substance B3 (pH reach): fixed in the record
- 1.4: the cytosol bullet now says three compounds, one laboratory, one preparation, that two were measured at
  millimolar concentrations and are not in `configs/`, and that the exposure comparison is not sourced here and is
  owed; the lysosome bullet no longer says the study's lipophilic amines perturb lysosomal pH at exposure; F4's
  inputs marked (0.18 measured for topiramate, 0.5 a test value); "What it implies" restated (direction stands; size
  for one compound in one preparation; lysosome unsized; zonisamide not read; what is owed listed).
- O-3e and section 0's Q3 row restated to match; section 0 no longer adds to its section.
- Answered, not fixed: the comparison of the bath concentrations with patients' exposure stays unsourced. The check
  itself could not source it; the repository's exposure rows were not located by a grep of `configs/` for topiramate
  (it is named in the targets, label protein-binding and EMA files, none of which holds a plasma range), so it is
  recorded as owed. Zonisamide and the magnetic-resonance sources were not read: new sourcing, beyond restating.

## Step 7. Substance B4 (shares from class weights): fixed in the record
- Cross-cutting finding 1, 5.2 inferred item 5, O-7a (ii), O-7c (ii) and O-7f: the class weight is a per-gene scale
  (`brain_expression_weights.py`, w_k(g) = x_k(g) / (max_j x_j(g) + 1)), so normalising it across a node's in-edges is
  not a share; the uniform-method rule named; the three cases given their three inputs (pool: holds, lacks abundance;
  convergence node: one scale across genes plus a transduction weight; `VM_c`: conductances); "computed from the
  expression table already used" withdrawn, the first wording kept as dated history; S23's +0.60 and -0.60 marked a
  test example.
- Section 4 (4.2 item 3, O-8a (ii)) left as written: the pool case compares one reaction's gene rule across classes,
  which the check says holds.

## Step 8. Substance B5 (resting-potential spread): fixed in the record
- 1.3, 2.3 (two measured bullets, "Inferred", "What it implies", "Not settled"), O-11c (ii) and section 0's Q11 row:
  the -61 to -94 mV range is now stated as within one cell type, in vivo, the more polarised of two states; no
  between-class figure was read; Tripathy et al.'s "six to nine" is a clustering on normalised multi-property data
  and the abstract's sentence on recording conditions is quoted; "of the order of the row's own terms" and "six to
  nine sets of constants" withdrawn, first wordings kept as dated history; -85 mV marked a test value. That classes
  differ rests on the thalamic window current and KCC2 and E_Cl, as the check allows.
- Answered, not fixed: per-type resting potentials under one convention (NeuroElectro) were not sourced. Reason: it is
  a table-sourcing pass of its own under the uniform-method rule, with a provider licence to verify (Opus), and the
  record now names it as the candidate source and as not tried. Europe PMC's full text of Tripathy et al.
  (`PMC4455486/fullTextXML`) answered 500 at 21:07:03Z (transient; not requested again, since the per-type values
  are in the database and not expected in the article's text).

## Step 9. Closing checks
- Europe PMC `PMC38339/fullTextXML` requested a fourth time at 21:10:26Z: timed out. Four requests in all (timeouts
  at 21:04 and 21:10, 500 at 21:05 and 21:06 UTC). Transient under the 429/503/500 rule, not a refusal; to be
  requested again by whoever sources the per-tier slopes. Section 7 of the record lists it.
- Section 7 gained a "Corrections of 12 December 2026" bullet listing the six findings applied.
- Added quotations compared with the saved copies by script and by grep: Huang and Ferrell (4 phrases), Ferezou (2),
  Puig and Gulledge (1), Wilson and Kawaguchi (1), Tripathy (2): all word for word. The encoder sentence is at line
  342 of `linear_response_encoder.py`, whole on that line (re-read by grep).
- New prose lines are within the record's wrap; `**` and backtick counts are even; the word the owner asked not to
  be used appears only in a journal's abbreviated title in the works table, as before.
- Not applied: the non-blocking findings N1 to N14 (substance) and N1 to N10 (mechanical); they were not in this
  pass's brief. One of them touches text edited here and is left as it was: mechanical N3 (the word "from" inside
  the Up-state quotation in 2.3).
- Citations and quotations changed: yes. Two works added to the works table (Ferezou et al. 2002, PMID 12196560;
  Puig and Gulledge 2011, PMID 22076606), with three new quotations; three phrases newly quoted from Huang and Ferrell
  1996 (and its existing quotation extended by "was found to be") and one from Tripathy et al. 2015; one quotation re-attributed (the encoder comment); Huang and Ferrell's
  figure moved from 6.1 to 6.2. No existing quotation's words were altered. Licences and `docs/references.bib`
  entries for the two added works are Opus work and are owed.
- No commit made. Files written: the record and this log; scratch pages folder
  `<scratchpad>/fable_queue_1212/FIX-SETTLE-FIXED_pages/` is empty (no page was read successfully).
- Model at the end: Fable 5.2, no fallback, no stopped reply.
