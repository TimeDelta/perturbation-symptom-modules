# Fix pass on `saturation_resting_concentrations_2026-12-12.md`: progress log (12 December 2026)

Run on Fable 5.2 (`claude-fable-5-2`). Brief: apply the four blocking findings (B1 to B4) of the substance check
(`.check.md`); the mechanical check (`.mech.md`) has no blocking finding. Edits only to the record and its table;
no commits. Each step is appended as it is done.

## Step 1. Read the record, the table, both checks (done)

- Record 246 lines, table 63 lines, as the checks describe them. Blocking: B1 (Pi 2.8-fold), B2 (ATP linear in
  option 1 (b)), B3 (adenosine range), B4 (Reinstrup glutamate unit, n, human range).
- Next: re-read Ballarin 1991 (saved abstract `SAT-B_pages/7d49765df00dca8c.txt`), Granerud 2025 (saved
  `SAT-B_check_pages/bd9b2b4e6da3c837.txt`), Ren 2015 (PubMed connector, PMC4772768).

## Step 2. Sources re-read (done)

- Ballarin et al. 1991, saved abstract `SAT-B_pages/7d49765df00dca8c.txt` (BioC, PMID 1877368): "we estimated resting
  levels in the striatal extracellular space to be 40, 110 and 580 nM, respectively" (adenosine, inosine,
  hypoxanthine; in vitro calibration) and, last sentence, "the physiological adenosine level in striatal extracellular
  space is in the range 40-460 nM". The abstract does not say what gives 460 (its own factors, 1.4-fold and 4.5-fold,
  give 56 and 180 nM). B3 confirmed.
- Granerud et al. 2025, saved `SAT-B_check_pages/bd9b2b4e6da3c837.txt` (BioC of PMC11889025; doi in the copy
  10.1007/s00701-025-06424-8; licence infon CC BY-NC-ND, not verified here). Table 3 header "Glutamate (µmol/L):".
  Reinstrup (2000), N 9: anaesthetised 1.0 µL/min 17 ± 12; awake immediately after surgery 1.0 µL/min 7 ± 5; awake
  0.3 µL/min glucose 1.7 ± 0.9, lactate 2.9 ± 0.9, pyruvate 166 ± 47, LPR 23 ± 4, glutamate 16 ± 16, glycerol 82 ± 44
  (the same values as the PubMed abstract). Text: "Glutamate levels were measured in four patients". Other glutamate
  rows: Kanthan (1995) 20.22 ± 3.39 (mean ± SEM), N 5, 2 µL/min, temporal lobe; Lindvall (2008) 1.66 ± 0.70, N 4,
  1 µL/min, awake; Buchanan (2016) 2.33 ± 1.97 (amygdala) and 2.84 ± 2.43 (hippocampus), N 5, 5 µL/min. "Four studies
  measured ... and four of glutamate." 20.22 / 1.66 = 12.2. Discussion: "This heterogeneity makes it difficult to
  compare the reported values" (of catheters, locations, diagnoses, perfusion rates). B4 confirmed. Kanthan, Lindvall
  and Buchanan were not read.
- Ren, Sherry and Malloy 2015, in full through the PubMed connector (PMC4772768, doi 10.1002/nbm.3384), about 19:10
  UTC; excerpts saved in the scratchpad, `fable_queue_1212/SAT-B_fix_pages/ren2015_excerpts.md` with its `.sha256`.
  Peak areas "converted to 31P metabolite concentration ... in reference to γ-ATP as an internal standard (CγATP = 3
  mM ...)"; non-localised excitation; "two distinct pools of Pi with an intensity ratio of ~ 1 : 3"; Eq. 10 and 11
  with kd = 0.05 mM, limits 10.82 and 8.32 ppm; Table 1 shifts α-ATP −7.56 ± 0.02, β-ATP −16.15 ± 0.05. Recomputed:
  δα−β 8.59, free Mg2+ 0.413 mM (0.34 to 0.52 for δα−β 8.64 to 8.54; the check wrote 0.34 to 0.53), MgATP share 0.892
  (0.87 to 0.91). No volume share of the extracellular space in the text. B1 and B2 confirmed.

## Step 3. Changes to the record (done; anchored replacements, each asserted unique; script
`fable_queue_1212/SAT-B_fix_tools/fix_record.py` in the scratchpad)

- Top: a dated line naming the fix pass and this log.
- **B1 (fixed).** Section 5: "and by 2.8-fold for Pi" struck; a dated passage says why Pi is not evidence (pool
  sizes per tissue, a ratio of amounts, volume shares unsourced) and that 0.30 mM is not usable as S0 of the `e` copy
  as it stands. The pH difference kept. Same wording carried to 4.1 (Ren's Pi values) and to the family A row of
  section 3's table ("for Pi two pool sizes per tissue, not two concentrations").
- **B2 (fixed; stated as open with the MgATP share beside it, and ATP and NAD+ taken out of (b)'s linear group).**
  Section 6, first bullet: the unsourced sentence replaced; NADH and acetyl-CoA keep "no source read gives"; NAD+
  "no source read says how much is bound"; ATP about 89% MgATP, the Km species read for no edge, so S0 about 2.5 or
  about 0.3 mM. Option 1: (b) is linear for NADH and acetyl-CoA only; a dated paragraph states what "linear" asserts
  (e = 1) and the choices for ATP and NAD+. New 4.2 bullet with the derivation, marked inferred; new 4.3 point 6;
  section 1 and 4.3 point 4 now point to the derived Mg2+ value (the table still enters no Mg2+ value).
- **B3 (fixed).** 4.1 and section 10: adenosine 40 to 460 nM, the authors' range quoted, 40 nM as the
  in-vitro-calibrated resting estimate.
- **B4 (fixed).** 4.1: unit micromolar on Granerud 2025 Table 3 (secondary), n = 4 for glutamate, the three other
  human values and the twelvefold span; 4.3 point 1 carries the human range; 4.3 point 5 closed with its date; option
  2 (b) no longer says "human available" without the span; section 10 gains a Granerud row.
- Three paragraphs reflowed to the line width after the edits (words unchanged; asserted).

## Step 4. Changes to the table (done; cell edits by row key, 12 columns asserted; `SAT-B_fix_tools/fix_table.py`)

- `MAM02751e` Pi: unit cell and note mark it NOT USABLE AS S0 FOR THE e COPY AS IT STANDS (B1); `MAM02751c` note says
  it is a pool size per tissue too.
- `MAM01371c` ATP note: "mostly Mg-bound" replaced by the 89% MgATP share, inferred, and the open Km-species question
  (B2). `MAM02482c` Mg2+ note names the derived value; the value cell stays empty, so the counts in the record's
  header (62 rows, 41 with a value) are unchanged.
- `MAM01280e` adenosine: value "40 to 460 (the authors' range); 40 is the resting estimate"; note quotes the range
  (B3).
- Four Reinstrup rows (`MAM01965e`, `MAM02403e`, `MAM02819e`, `MAM01974e`): second source Granerud 2025, marked a
  secondary source for the same study. Glutamate row: unit confirmed, n = 4, the four human values. The
  receptor-current glutamate row's note carries the human range (B4).

## Step 5. Answered, not changed

- B2 offered two fixes; both were taken together (out of the linear group, and stated as open). The pass did not pick
  a value for ATP's S0: which species each Km refers to is unread, and choosing is the owner's.
- B4 (i) says "4.3 point 5 can close": closed for the unit, with the primary article still named as the check.
- The n of the three other Reinstrup rows is left as nine patients: the review gives a per-analyte n for glutamate
  only.
- Non-blocking findings (N1 to N14 of the substance check, N1 to N11 of the mechanical check) were outside this
  brief and are not applied, except that N1's derivation enters 4.2 because B2 rests on it. Still owed: "Eight works
  rest on their abstract alone" (nine), the second Erecińska PMID's label, the taurine row's marker, PMCIDs, N3 to N14.

## Step 6. Citations and quotations changed

- New work cited: Granerud et al. 2025 (PMID 40055196, PMC11889025, doi 10.1007/s00701-025-06424-8). Needs a
  bibliography entry and a licence check on Opus.
- New quotations: Ballarin 1991 "the physiological adenosine level in striatal extracellular space is in the range
  40-460 nM"; Granerud 2025 "Glutamate (µmol/L)", "Glutamate levels were measured in four patients", "makes it
  difficult to compare the reported values"; Ren 2015 "two distinct pools of Pi with an intensity ratio of ~ 1 : 3".
  The record's own earlier wording is quoted six times as dated history. Each new source quotation is owed a
  word-for-word check on Opus.
- No existing quotation was altered. One reflowed paragraph holds existing quotations ("near 25 nM"); its words are
  unchanged.

Nothing committed. Finished.
