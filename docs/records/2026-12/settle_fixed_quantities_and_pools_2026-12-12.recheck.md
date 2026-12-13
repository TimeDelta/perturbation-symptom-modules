# Recheck of the fix to `settle_fixed_quantities_and_pools_2026-12-12.md` (12 December 2026)

Model: Fable 5.2 (`claude-fable-5-2`), named in the system prompt; no fallback, no stopped reply. This pass wrote this
report and its log (`settle_fixed_quantities_and_pools_2026-12-12.recheck.progress.md`) and edited nothing else. No
commit. It read the record as it stands in the worktree `fable-queue-1212` (uncommitted, last written 21:11 UTC), the
two checks (`.check.md`, `.mech.md`) and the fix log (`.fix.progress.md`); there is no earlier fix or recheck log
beside the record. Sources were re-read from the saved copies in `<scratchpad>/fable_queue_1212/` (A is
`SETTLE-FIXED_pages/`, C is `CHECK-SETTLE-FIXED_pages/`); no new page was requested. No graph measurement was taken;
the record's counts are from scratch graph H (8 December 2026 build, not v5), as it says.

**Result: all six findings are met in the record. None is still blocking.** Where the fix log answered instead of
fixing (work it did not do), each answer holds, and the record states each as owed.

| # | Finding | Verdict | Where in the record |
| --- | --- | --- | --- |
| 1 | mechanical B1, attribution of "five reactions ..." | Met | 5.2, inferred item 2 (lines 919 to 924) |
| 2 | substance B1, the cascade's 4 to 5 as an edge slope | Met | 6.1 row "One covalent-modification step"; 6.2; 6.3 items 1 and 5; O-20b; O-20e; section 7; section 0, Q20 |
| 3 | substance B2, the sign part of A4 | Met | 5.1 (measured bullet, graph-H paragraph, inferred items 2 and 3); 5.3; O-7e; O-7f; section 0, Q7 |
| 4 | substance B3, reach of the pH conclusion | Met | 1.4 (cytosol and lysosome bullets, F4, "What it implies"); O-3e; section 0, Q3 |
| 5 | substance B4, shares from class weights | Met | cross-cutting finding 1; 5.2 item 5; O-7a (ii); O-7c (ii); O-7f |
| 6 | substance B5, resting-potential spread and "six to nine" | Met | 1.3; 2.3; O-11c (ii); section 0, Q11 |

## Finding by finding

**1. Met.** The record now reads "the encoder's comment on its `"limiting_step"` option, "five reactions each at 2
percent of capacity pass about 2 percent of the flux", ... a code comment that attributes the sentence to nobody, and
not the owner's words". Re-read: `mechanistic_pathway_learning/models/linear_response_encoder.py` line 342 holds the
sentence whole and unattributed; the owner's quoted words in that comment block (lines 333 to 334) are the "min along
the path" ruling, which the record quotes at line 816. A search of the worktree finds the sentence in no tracked file
but that one, the record, and the checks and logs. The log's answer (no message of the owner found, so the fix is the
re-attribution) holds.

**2. Met.** Huang and Ferrell 1996, abstract (A:2a066b2cda4dab5c), re-read: the cascade is "a highly conserved series
of three protein kinases", and "The stimulus/response curve of the MAPK was found to be as steep as that of a
cooperative enzyme with a Hill coefficient of 4-5". The record enters it once, in 6.2, as a system slope over three
tiers; 6.1 gives no measured per-step slope; 6.3 item 1 rests O3's finding on 3.0, 3.4 and the endocrine edge; item 5
withdraws "about 5", states the 125, and marks the cube root as arithmetic; O-20b's bound of 5 and option (iii)
remain only as dated history; section 0's Q20 row says "no per-edge slope is sourced for regulatory edges". The
log's answer on the per-tier coefficients (full text not obtained: connector had none, Europe PMC timed out twice and
answered 500 twice) holds as a transient failure, is listed in section 7, and is owed again; nothing in the record
rests on a per-tier value.

**3. Met.** Ferezou et al. 2002 (C:66fd265cf0cef8f7) and Puig and Gulledge 2011 (C:5be5cd300454d27f) re-read; the
three quotations are word for word. Against Avesar and Gulledge 2012 (A:6648e95f0510a168; 84% of layer 5 pyramidal
neurons inhibited through 5-HT1A), the record now says one sourced reversal lies between `cortical_interneuron` and
`excitatory_neuron`, that the sign part of A4 is live for that case, and that no further search was made, with the
limits the finding listed (a subset of the class, abstracts, different species, route count on v5 owed). "Falls to
A12" is gone from 5.1, 5.3, O-7e and section 0. The class mapping was re-read in `brain_expression_descriptors.py`
(line 71). The log's answer (no further search for between-class cases) holds: the finding asked for the restating,
and the record names the untried candidates.

**4. Met.** Leniger et al. 2002 (A:0791c0b4faf6702d) and 2004 (A:6c49d396fed31f4f) re-read; concentrations and
figures as the record gives them. A grep of `configs/` in this worktree finds neither sulthiame (either spelling) nor
acetazolamide; topiramate is in seven files and zonisamide in one. The record now says the measured fall that bears on
a study compound is topiramate's alone (one paper, one laboratory, CA3 somata, one slice model), that the class
effect is shown only at millimolar concentrations of two compounds outside the study, that the lysosome has a
direction and no size, and that the exposure comparison and zonisamide are owed. Section 0's Q3 row no longer adds to
its section. The log's answer (exposure comparison unsourced, zonisamide and magnetic-resonance sources not read)
holds as owed work.

**5. Met.** `brain_expression_weights.py` re-read (docstring and `relative_expression_weights`): w_k(g) = x_k(g) /
(max_j x_j(g) + 1), each gene relative to its own top class. The record now says so in cross-cutting finding 1, 5.2
item 5 and O-7a (ii), names the uniform-method rule, separates the three cases (pool: holds, lacks abundance;
convergence node: one scale across genes and a transduction weight; `VM_c`: conductances), withdraws "computed from
the expression table already used" as dated history, and marks S23's +0.60 and -0.60 as a test example.

**6. Met.** Wilson and Kawaguchi 1996 and Tripathy et al. 2015 re-read (A:`pubmed_connector_metadata_batch1.json`).
The record now gives -61 to -94 mV as the Down state among neurons of one cell type in vivo, says no between-class
figure was read, quotes Tripathy et al. on recording conditions, reads "six to nine" as a clustering and not as sets
of constants, marks -85 mV a test value, and rests "classes differ" on the thalamic window current and on KCC2 and
E_Cl. The log's answer (per-type resting potentials from NeuroElectro not sourced; a table-sourcing pass with a
licence to verify) holds: no statement left in the record needs the table, and 2.3 and O-11c (ii) name it as not
tried.

## Mechanical checks of the corrected text

- Thirteen quoted phrases compared by script with the saved copies or the code (Huang and Ferrell 4, Ferezou 2, Puig
  and Gulledge 1, Wilson and Kawaguchi 1, Tripathy 2, Leniger 2, the encoder sentence): all word for word.
- The two added works-table rows match the saved Europe PMC records: Ferezou 2002, J Neurosci, PMID 12196560,
  PMC6757992, DOI 10.1523/jneurosci.22-17-07389.2002; Puig 2011, Mol Neurobiol, PMID 22076606, PMC3282112, DOI
  10.1007/s12035-011-8214-0.
- `**` and backtick counts are even. The word the owner asked not to be used appears once, in a journal's
  abbreviated title in the works table (line 1241), as before the fix.

## Remarks, none blocking

1. *1.4, "What it implies" (lines 292 to 293).* "its size at therapeutic exposure is sourced for topiramate's
   cytosolic effect alone" leans on 25 to 50 uM being near topiramate's therapeutic range, which the same paragraph
   lists as owed. The sentence would be exact as "its size is sourced for topiramate's cytosolic effect at 25 to 50
   uM alone", until the comparison is sourced. (From memory and not read here, so not evidence: the usual reference
   range for topiramate in plasma is of the same order as that bath concentration.)
2. *5.1, graph-H paragraph.* The Ferezou abstract also says "The 5-HT3B subunit was never detected, indicating that
   5-HT3Rs expressed by neocortical interneurons did not contain this subunit". The record reports H's `binds` edges
   to `GENE:HTR3A` and `GENE:HTR3B` without it; it bears on which edge carries the cortical route.
3. *O-7a (ii), the raw-nCPM candidate.* `brain_expression_weights.py` (docstring, lines 30 to 33) says a class's
   value is its largest nCPM over the class's cluster types, so "A ratio of two genes' class values can therefore
   pair different cluster types" (the VAMP1 case of decision 9.68). The candidate "one scale across genes" carries
   that limit as well as ambient RNA; the record names only the second.
4. *6.2, the cascade bullet.* Its last sentence ("the tiers of such a cascade do multiply: each tier's product is the
   next tier's catalyst") is reasoning and sits under "Measured"; it belongs under "Inferred". The abstract's order is
   prediction from rate equations, then confirmation in extracts, which the record's wording keeps.
5. *Section 7, single-source figures.* The between-class serotonin case (one paper for the depolarisation, one for
   the inhibition, a review beside them) is not in the list; 5.1 item 3 states its limits.
6. *Owed, as the fix log says, and carried forward:* Europe PMC `PMC38339/fullTextXML` to be requested again (four
   transient failures, not a refusal); a search for further between-class reversals; the exposure comparison and
   zonisamide; a per-type resting-potential table under one convention; licence verification and
   `docs/references.bib` entries for Ferezou et al. 2002 and Puig and Gulledge 2011 (Opus); the non-blocking findings
   of both checks (substance N1 to N14, mechanical N1 to N10), among them mechanical N3: the record's Up-state
   quotation in 2.3 reads "from -71 to -40 mV" where the abstract has "form".
