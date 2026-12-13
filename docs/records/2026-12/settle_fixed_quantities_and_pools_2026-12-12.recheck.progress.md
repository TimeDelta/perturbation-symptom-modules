# Recheck log: fix of `settle_fixed_quantities_and_pools_2026-12-12.md` (12 December 2026)

Model: Fable 5.2 (`claude-fable-5-2`), named in the system prompt, checked at the first step. This pass writes only
this log and the `.recheck.md` report; it edits nothing else and makes no commit.

## Step 0
Read the fix log (`.fix.progress.md`) in full. No earlier recheck log beside the record. Next: read the corrected
passages of the record against the six findings, then re-read the saved sources and the code.

## Step 1. Findings 1 and 2 read against the record, the code and the saved abstract
- Finding 1: record lines 919-924 (5.2, inferred item 2) now attribute the sentence to the encoder's comment on its
  `"limiting_step"` option and say it is not the owner's words. `linear_response_encoder.py` line 342 holds the
  sentence whole, unattributed (re-read, lines 333-345; the owner's quoted words in that block are "min along the
  path ..." only). `git grep`-style search of the worktree: the sentence is in no other tracked file but the checks
  and logs of this record. The record quotes the "min along the path" ruling at line 816. Met.
- Finding 2: Huang and Ferrell 1996 abstract re-read (A:2a066b2cda4dab5c): "a highly conserved series of three
  protein kinases"; "the cascade arrangement has unexpected consequences"; "found to be as steep as that of a
  cooperative enzyme with a Hill coefficient of 4-5"; "even though it was not assumed that any of the enzymes in the
  cascade were regulated cooperatively". Record 6.1 (one covalent-modification step, no measured per-step slope),
  6.2 (system slope over three tiers, quotations word for word), 6.3 items 1 and 5, "Not settled", O-20b, O-20e,
  section 7 and section 0's Q20 row read: all consistent. `grep` for "about 5", "(0, 5)": only the dated history in
  O-20b. Met. Small remarks for the report: 6.2's last sentence ("the tiers of such a cascade do multiply") is
  reasoning and stands under "Measured"; the abstract's steepness is predicted by the rate equations and confirmed in
  extracts, as the record says.
Next: findings 3 to 6 (sections 5.1, 5.3, O-7; 1.4, O-3e; cross-cutting 1, 5.2 item 5; 1.3, 2.3, O-11c).

## Step 2. Findings 3 to 6 read against the record, the saved abstracts and the code
- Finding 3: Ferezou et al. 2002 (C:66fd265cf0cef8f7) and Puig and Gulledge 2011 (C:5be5cd300454d27f) abstracts
  re-read; Avesar and Gulledge 2012 (A:6648e95f0510a168) re-read. Record 5.1 (new measured bullet, graph-H
  paragraph, inferred items 2 and 3), 5.3, O-7e, O-7f and section 0's Q7 row say the sign part is live between
  `cortical_interneuron` and `excitatory_neuron` for one sourced case, with the limits. `grep`: "falls to A12" is
  gone; "no reversal was read" only as dated history. `brain_expression_descriptors.py` line 71 maps "mge derived
  interneuron" and "cge derived interneurons" to `cortical_interneuron`. Met. Log's answer (no further search; a
  pass of its own) holds: the record says "No further search was made" and lists the candidates.
  Remarks: the Ferezou abstract says "The 5-HT3B subunit was never detected" in these interneurons, which bears on
  H's `binds` edge to `GENE:HTR3B` and is not in the record; the new case is not in section 7's single-source list.
- Finding 4: Leniger 2002 (A:0791c0b4faf6702d) and 2004 (A:6c49d396fed31f4f) abstracts re-read; concentrations and
  figures as the record gives them. `grep -rli` of `configs/`: no file names sulthiame, sultiame or acetazolamide;
  topiramate in 7 files; zonisamide in `drug_label_protein_binding.csv`. Record 1.4 (cytosol and lysosome bullets,
  F4, "What it implies"), O-3e and section 0's Q3 row restated as the finding asks. Met. Log's answer (exposure
  comparison owed, zonisamide not read) holds, and the record says both. Remark: "its size at therapeutic exposure
  is sourced for topiramate's cytosolic effect alone" (line 292-293) leans on the comparison the same paragraph
  lists as owed; wording, not blocking.
- Finding 5: `brain_expression_weights.py` re-read (docstring lines 12-34, `relative_expression_weights` lines
  84-87; `DETECTION_THRESHOLD_NCPM = 1.0`): w_k(g) = x_k(g) / (max_j x_j(g) + 1), a per-gene scale; the relative
  form was chosen because of ambient RNA, as the record says. Cross-cutting finding 1, 5.2 item 5, O-7a (ii), O-7c
  (ii), O-7f restated; uniform-method rule named; S23's figures marked a test example; first wordings kept as dated
  history. Met. Remark: the docstring also says a class's value is its largest nCPM over the class's cluster types,
  so a ratio of two genes' class values "can therefore pair different cluster types" (decision 9.68's VAMP1 case):
  the raw-nCPM candidate of O-7a (ii) carries that limit too, and the record does not say so.
- Finding 6: Wilson and Kawaguchi 1996 and Tripathy et al. 2015 abstracts re-read (A:batch1). Record 1.3, 2.3,
  O-11c (ii), section 0's Q11 row restated: within one cell type, one of two states; no between-class figure read;
  the superclass count is a clustering, not sets of constants; -85 mV a test value; NeuroElectro named, not tried.
  Met. Log's answer (per-type table not sourced; a pass of its own with a licence to verify) holds, since nothing
  in the record now rests on a between-class size.
- Quotations by script: 13 phrases (Huang and Ferrell 4, Ferezou 2, Puig 1, Wilson 1, Tripathy 2, Leniger 2, the
  encoder sentence) are word for word in the record and in the saved copy or the code. Works-table rows for
  Ferezou 2002 and Puig 2011 match the saved Europe PMC records (PMID, PMCID, DOI, journal abbreviation).
  `**` and backtick counts even.
Next: write the report.

## Step 3. Report written
`settle_fixed_quantities_and_pools_2026-12-12.recheck.md`. All six findings met; none blocking. Model at the end:
Fable 5.2, no fallback, no stopped reply. Nothing but this log and the report was written; no commit.
