# Progress log: oxcarbazepine carbonyl-reducing enzymes from the two owner-supplied papers

Pass on Fable 5.2, started 2 January 2027. Repo commit at start: f4643bd7.
Task: check the prepared oxcarbazepine rows against Malatkova et al. 2014 and Ichida et al. 2023 (full text,
not the abstracts the rows rest on). Say, for every enzyme, which metabolic step the paper puts it on
(reduction of the parent oxcarbazepine, or conjugation of the monohydroxy derivative/licarbazepine); the
evidence kind; any fraction and its kind (dose share / in-vitro metabolism share / fold change); and whether
the paper confirms, corrects or does not reach each prepared row. No gene by analogy (9.97); "AKR" is not a
closed HGNC group (9.202). Sourced fraction used where one exists, its kind marked (9.207). Do not commit.

## Prepared rows, as they stand (read first)
Source: docs/records/2026-12/clearing_enzyme_coverage_resume_2026-12-23_rows_a.csv (sweep A, 24 Dec 2026,
Fable, from ABSTRACTS only), and line 297 of the 2026-12-08 proposed_clears_rows.csv / batch2.

- Old line 297 (proposed_clears_rows.csv): oxcarbazepine, enzyme blank, "cytosolic reductases and UGT, not
  named", role unknown, gives_an_edge False, 0 sources.
- Sweep A rows_a.csv (would supersede line 297), all candidate-edge True, role "contributing", abstracts only:
  AKR1C1, AKR1C2, AKR1C3, AKR1C4  -- "one of four aldo-keto reductases with the highest activities" (Malatkova)
  CBR1  -- "also significant" (Malatkova); included in Ichida's 5 cytosolic isoforms
  CBR3  -- "also significant" (Malatkova only; NOT among Ichida's constructed isoforms); recorded as a tension
           because Ichida's 5 isoforms sum to ~100%.
- fraction_or_size in every row: "no fraction stated for this isoform"; Ichida abstract: the cytosolic isoforms
  tested sum to "almost 100%" of reductase activity, by relative expression factors (a share of in-vitro
  metabolism for the GROUP, not per isoform).
- US label sentence held on the rows: "Oxcarbazepine is rapidly reduced by cytosolic enzymes in the liver to
  its 10-monohydroxy metabolite, MHD, which is primarily responsible for the pharmacological effect of
  oxcarbazepine." (names the activity, the reduction of the PARENT; names no member.)

## AGNP guideline entry (read, docs/records/2026-12/agnp_guideline_enzymes_2026-12-29.md sec 4.2)
Table 1 cell: "Oxcarbazepine  AKR, UGT2B15, P-gp (ABCB1) (HLA-B (A), HLA-A ...)". Refs 100/152/238/305.
Guideline does NOT say whether UGT2B15 acts on parent or derivative (the 9.97 gap). AGNP pass ruling: AKR =
no gene (superfamily, 9.202 excludes it); UGT2B15 = hold, step not shown; ABCB1 = transporter, not clearing.
Guideline is secondary (cites Oda 2015 review, Barski 2008 review, Wang 2015). Not a second independent source.

## Step distinction (the heart of this pass)
Oxcarbazepine (parent) --reduction--> 10-monohydroxy derivative (MHD / licarbazepine, the active compound)
--glucuronidation--> MHD glucuronide. Only the REDUCTION (parent -> MHD) is a clearing edge on the parent's
node. UGT acting on MHD is an edge on the derivative, not the parent.

## Reading plan
1. Malatkova 2014 (PDF, all pages) -> which genes, which step, species, compound tested, evidence kind,
   any fraction/rank/CLint, confirm/correct/not-reach each row. Write its section before opening Ichida.
2. Ichida 2023 (PDF, all pages) -> same.
3. Compare; recommend (no change made).

## STOP (2 January 2027) -- model changed off Fable
A system notice changed this session's model from Fable 5.2 to Opus 4.8 mid-pass, before I opened either
PDF. Reading the papers and turning them into claims is research, which CLAUDE.md confines to Fable, so I
stopped at once and opened neither Malatkova_2014 nor Ichida_2023 on the other model.

What was saved at the stop: this progress log only. It holds (a) the prepared oxcarbazepine rows verbatim
from rows_a.csv (AKR1C1/2/3/4, CBR1, CBR3; all "contributing"; abstracts only), (b) the AGNP Table 1 entry
and its 9.97 gap, (c) the step distinction, (d) the reading plan. No paper was read; no finding about the
papers' full text exists yet. No report file was written (nothing to summarise).

For a successor on Fable: start at "Reading plan" step 1. Read
data/raw/owner_supplied/2026-12-29/Malatkova_2014_CBI_oxcarbazepine_carbonyl_reducing.pdf whole with
pdfplumber first, write its section, then Ichida_2023_DMD_AKR_SDR_contributions.pdf. The whole task brief is
in the spawning message; nothing here has been overtaken.
