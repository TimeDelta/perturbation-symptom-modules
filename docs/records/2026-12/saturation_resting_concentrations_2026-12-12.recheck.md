# Recheck of the fix to `saturation_resting_concentrations_2026-12-12.md` (findings B1 to B4)

12 December 2026. Run on Fable 5.2 (`claude-fable-5-2`). The brief: for each blocking finding of the substance check
(`saturation_resting_concentrations_2026-12-12.check.md`), say whether the record as fixed now meets it, or whether
the fix log's answer holds (`saturation_resting_concentrations_2026-12-12.fix.progress.md`). This pass edited nothing
but this file and its log (`saturation_resting_concentrations_2026-12-12.recheck.progress.md`); nothing was committed.

**No graph was measured**, by the record, the checks, the fix or this pass.

**Result: all four findings are met. No finding is still blocking.** The four answers the fix log gives in place of
a change hold. Seven things are left that do not block (section 3).

## 1. What was read

- The record (298 lines) and its table (63 lines, 12 columns on every line, 41 rows with a value, so the header's
  "62 rows: 41 with a value, 21 marked not sourced" still holds), as they stand after the fix.
- Ballarin et al. 1991, the saved abstract (`SAT-B_pages/7d49765df00dca8c.txt`, PMID 1877368).
- Granerud et al. 2025, the saved BioC copy (`SAT-B_check_pages/bd9b2b4e6da3c837.txt`, PMC11889025), its Table 3
  parsed row by row and the paragraphs on each human study.
- Ren, Sherry and Malloy 2015, in full, by this pass's own call to the PubMed connector (according to PubMed;
  PMC4772768, PMID 26404723, [doi 10.1002/nbm.3384](https://doi.org/10.1002/nbm.3384)), and the fix pass's excerpt
  file (`SAT-B_fix_pages/ren2015_excerpts.md`), which agrees with the text returned.

The saved pages are under
`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1212/`.

## 2. The four findings

### B1. Pi read as a concentration difference: met

- Section 5 no longer holds "and by 2.8-fold for Pi" except as the dated quotation of what it read. It now says Pi is
  not evidence that the `c` and `e` copies need separate S0, that 0.85 and 0.30 mM are pool sizes per tissue and 2.8
  a ratio of amounts, and that 0.30 mM "is not usable as S0 of the `e` copy as it stands". The pH difference is kept.
- The table's `MAM02751e` row is marked "NOT USABLE AS S0 FOR THE e COPY AS IT STANDS" in the note and "a pool size,
  not a concentration in extracellular fluid" in the unit cell; the `MAM02751c` row says it is a pool size too. The
  same reading is carried to 4.1 and to the family A row of section 3.
- Source, re-read: Ren et al. 2015 convert "the area of the fitted 31P peaks" to a concentration "in reference to
  γ-ATP as an internal standard" taken as 3 mM (their Eq. 1), from "a non-localized block-shaped excitation pulse",
  and write "two distinct pools of Pi with an intensity ratio of ~ 1 : 3" (quoted word for word in the record). The
  text gives no volume share for either pool. The record's account is what the paper says.

### B2. ATP left linear in option 1 (b): met

- Option 1 (b)'s linear group is now NADH and acetyl-CoA only. A dated paragraph says ATP and NAD+ are open, says
  what "linear" asserts (e = 1, S0 far below K), gives the MgATP share beside ATP and lists the choices for the owner
  (marked total; total times the MgATP share; each edge held until its Km's species is read). No S0 is chosen.
- Section 6's first bullet keeps "by an amount no source read gives" for NADH and acetyl-CoA only; for NAD+ it says
  no source read says how much is bound; for ATP it gives the share and says the Km species "was read for no edge".
  4.3 gains point 6 for that open question, and 4.2 carries the derivation, marked inferred.
- Source, re-read: Eq. 10 is [Mg2+] = kd (δATP − δα−β) / (δα−β − δMgATP) with kd = 0.05 mM and limits 10.82 and
  8.32 ppm; Eq. 11 is [MgATP] = [Mg2+] / (kd + [Mg2+]) × [ATP]t; Table 1 prints α-ATP −7.56 ± 0.02 and β-ATP −16.15
  ± 0.05 ppm. All as the record states.
- Arithmetic, recomputed here: δα−β = 8.59; free Mg2+ = 0.05 × 2.23 / 0.27 = 0.413 mM; share 0.413 / 0.463 = 0.892.
  For δα−β of 8.54 and 8.64: 0.518 and 0.341 mM, shares 0.912 and 0.872. So "about 0.41 mM (0.34 to 0.52)" and
  "about 89% (87 to 91%)" hold, as do "about 2.5 mM or about 0.3 mM" of 2.82 mM (2.52 and 0.30), "about 12%"
  (1 / 0.892 = 1.12) and "about ninefold" (1 / 0.108 = 9.3).
- The record says the paper's own Mg2+ value is in its Fig. 2b and was not read, and that the result turns on the
  calibration constants. That is still true: the connector returns the figure's caption only.

### B3. Adenosine carried as the low end of the authors' range: met

- 4.1, the `MAM01280e` row and section 10 now carry "40 to 460 nM", the authors' range, with 40 nM named as the
  resting estimate by in vitro calibration. No place still carries 40 nM alone except the dated quotation of the old
  wording.
- Source, re-read: the abstract has "we estimated resting levels in the striatal extracellular space to be 40, 110
  and 580 nM, respectively" (adenosine, inosine, hypoxanthine; "using in vitro calibration") and ends "the
  physiological adenosine level in striatal extracellular space is in the range 40-460 nM". The record's quotation is
  word for word. Its statement that the abstract does not say what sets the upper end is correct: the abstract's own
  factors, 1.4-fold and 4.5-fold, give 56 and 180 nM, not 460.

### B4. Human microdialysis glutamate (unit, n, range): met

- Unit: 4.1 and the glutamate row say micromolar on Granerud et al. 2025's Table 3, call it a secondary source for
  the same study, and say the article was not read. 4.3 point 5 is closed with its date, with Reinstrup's own text
  still named as the primary check.
- n: the glutamate row and 4.1 say four of the study's nine patients.
- Range: 4.1 lists the three other human studies; 4.3 point 1 and option 2 (b) carry "1.7 to 20 µM" across four
  studies, none corrected for recovery; the receptor-current row's note carries the same.
- Second source: Granerud 2025 is in the second-source cell of all four Reinstrup rows, marked "a secondary source
  for the same study, not a second measurement", and has a row in section 10.
- Source, re-read (Table 3, column "Glutamate (µmol/L):"): Reinstrup (2000), N 9, 17 ± 12 anaesthetised at 1.0
  µL/min, 7 ± 5 awake immediately after surgery at 1.0, 16 ± 16 awake at 0.3, on a row whose glucose, lactate and
  pyruvate are 1.7 ± 0.9, 2.9 ± 0.9 and 166 ± 47; Kanthan (1995), N 5, 2 µL/min, temporal lobe, 20.22 ± 3.39 (mean ±
  SEM); Lindvall (2008), N 4, 1 µL/min, awake, 1.66 ± 0.70; Buchanan (2016), N 5, 5 µL/min, awake, 2.33 ± 1.97
  (amygdala) and 2.84 ± 2.43 (hippocampus). Text: "Glutamate levels were measured in four patients"; "four of
  glutamate"; "This heterogeneity makes it difficult to compare the reported values." 20.22 / 1.66 = 12.2. Every
  number, flow rate, region and state the record gives for these studies is in the copy.

### The fix log's answers (things answered, not changed): all hold

- B2, both offered fixes applied together and no S0 chosen for ATP: holds. The finding offered either; the record
  does both, and choosing a value would need the Km species, which nobody has read.
- B4, the n of the glucose, lactate and pyruvate rows left at nine: holds. The review gives N = 9 for the study and
  a separate n for glutamate only.
- B4, 4.3 point 5 closed for the unit only: holds, and the record says the source is secondary.
- The Mg2+ range written as 0.34 to 0.52 where the check wrote 0.34 to 0.53: holds. 0.518 rounds to 0.52, and the
  record states the basis (δα−β of 8.64 to 8.54).

## 3. Not blocking

1. **Section 1 still lists Pi "(inside and outside cells)" under "Tier 1, reached with a number"** with no pointer to
   section 5. A number was reached, so the line is not false, but a reader of section 1 alone would take the outside
   value as usable. A pointer ("the outside value is a pool size, section 5") would close it.
2. **The Mg2+ range uses one shift's SD.** 8.64 to 8.54 is δα−β ± 0.05, the SD of β-ATP. With both printed SDs at
   their extremes (8.52 to 8.66) free Mg2+ runs 0.32 to 0.58 mM and the MgATP share 0.86 to 0.92. The record states
   which interval it used, and "about 89%" does not move.
3. **Ren et al. 2015 themselves print the word concentration for the two Pi values** ("They correspond to a
   concentration of 0.85 mM (Pi in) and 0.30 (Pi ex)"). The record's reading of them as pool sizes rests on the
   paper's Eq. 1 and the non-localised acquisition, which 4.1 and section 5 state; it is a reading of the method,
   not the authors' own caveat, and a clause saying so would keep the two apart. That the ratio "shrinks and may
   reverse" once divided by volume shares is the check's reasoning, with no source read behind it, as the record
   says.
4. **The MgATP share is Ren's, applied to Zhu's total.** Ren's Eq. 11 takes [ATP]t = 3 mM; the record's "about 2.5
   mM or about 0.3 mM" applies the share to Zhu et al. 2021's 2.82 mM. Both are in the record; the 6% difference
   between the two laboratories' ATP is the substance check's N10, still owed.
5. **Reinstrup's two other glutamate values are in the review and not in the record**: 17 ± 12 µM anaesthetised and
   7 ± 5 µM awake immediately after surgery, both at 1.0 µL/min. They lie inside the 1.7 to 20 µM span, so nothing
   changes, but they show the spread within one study.
6. **"Taken as healthy" is the review's classification.** Kanthan's and Buchanan's patients had temporal lobe
   epilepsy, with probes in the temporal lobe and in the amygdala and hippocampus; Kanthan's five were under
   neuroleptic analgesia (two) or general anaesthesia (three). The record's phrase "in tissue taken as healthy"
   covers it without saying whose judgement it is.
7. **Still owed, as the fix log lists**: "Eight works rest on their abstract alone" (nine), the second Erecińska PMID
   label, the taurine row marker, PMCIDs, the substance check's N2 to N14; and on Opus, the bibliography entry and
   licence verification for Granerud et al. 2025 and the word-for-word check of the new quotations. This pass found
   each new quotation in its source while reading for substance (Ballarin's range, Granerud's three, Ren's "~ 1 : 3"),
   which does not stand in for the Opus step.
