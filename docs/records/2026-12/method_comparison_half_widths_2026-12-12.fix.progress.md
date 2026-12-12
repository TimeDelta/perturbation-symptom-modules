# Fix log: blocking findings of the two checks applied to `method_comparison_half_widths_2026-12-12.md` (12 December 2026)

Fix pass on Fable 5.2 (`claude-fable-5-2`). It edits only the record; no commit, no decision row, config or code.
Findings: mechanical B1, B2 (`...mech.md`, Opus) and substance B1 to B5 (`...check.md`, Fable). Each is fixed in the
record or answered here with a reason. Appended after every source re-read and every change.

## Step 0. Start
- Read the record (470 lines), the substance check and the mechanical check. Next: re-read the sources behind each
  finding (saved pages in the pass folder and the check's folder, the inventory's headings, `docs/references.bib`, row
  9.154), then edit.

## Step 1. Saved sources re-read (no change to the record yet)
- Inventory headings (`..._inventory.md`): 3.1 plasma unbound fraction; 3.2 mouse unbound fractions and Kp,brain; 3.3
  Kp,uu,brain; 3.4 therapeutic concentration and half-life; 3.5 clearance, fraction excreted, blood-to-plasma ratio;
  3.6 affinities; 3.7 membrane constants; 3.8 resting pH; 3.9 evidence-model rates; 3.10 expression. Mechanical B1
  confirmed.
- `docs/references.bib`: `uchimura2010prediction` (line 3158), `longhi2011transil` (6800), `ryu2018impact` (18100),
  `temme2025influence` (18120) are present with the PMIDs the check gives. Mechanical B2 confirmed.
- PMID 39661123, saved Europe PMC abstract (`P25_pages/reader/d014c1cb27c946c4.txt`): "The median (range) total ...
  plasma concentration was 108.6 (5.2-233) mg/L. The median unbound concentration measured by equilibrium dialysis and
  ultrafiltration was 14.5 (0.7-52.9) and 23.3 (0.9-79.2) mg/L". 14.5/108.6 = 13 percent (ratio of medians, my
  arithmetic). Substance B2's premise confirmed.
- Loryan et al. 2022, saved full text (`P25_pages/pmc_PMC9246790_loryan2022.json`): the "where the variability comes
  from" sentence follows "Some companies (21%) developed acceptance criteria regarding inter-individual variability in
  K_p,uu,brain_ determined across three rats. In this context, ...". Substance B5 confirmed. "considering experimental
  variability (42)" confirmed; reference 42 not followed.
- `consensus_08_ljp_rmp.txt`, result [5]: Vazetdinova et al. 2022, DOI 10.3389/fnmol.2022.979479, abstract: "Resting
  membrane potential values and slow voltage shifts showed variability and were typically attenuated during CA/CC
  recordings by ~10-20% relative to WC values." `consensus_13_chloride_methods.txt`, result [3]: Kyrozis and Reichling
  1995, DOI 10.1016/0165-0270(94)00116-x, abstract: driving force "remained stable at values that differed
  significantly from values that would be expected if [Cl-]i were biased towards pipette [Cl-]" (no number in the
  abstract). Substance B4's two saved hits confirmed.
- Next: re-read Metsu et al. 2020 full text and the Fricker 1999 abstract through the PubMed connector; row 9.154.

## Step 2. Connector re-reads (PubMed; according to PubMed)
- Metsu et al. 2020, full text, PMC7378073 ([DOI](https://doi.org/10.1038/s41598-020-69102-y)): Table 1 confirmed
  (dialysis 1.56 percent at 25 C, CV 4.96; 0.64 percent at 37 C, CV 6.61; n = 5 per condition; ultrafiltration medians
  0.88 and 0.61 percent); "Accuracy and precision of UF method were 121.5% and 27.2%". Found beyond the check: the
  paper prints accuracy as "(mean R_UF/ED_ − 1) × 100" but judges it against "100 + /− 20%", so 121.5 is read as a
  mean ratio of about 1.2, an inference, and the record says so. The compound is "highly bound to plasma proteins
  (> 99%)" in the paper's words.
- Fricker, Verheugen and Miles 1999, abstract, PMID 10358119 ([DOI](https://doi.org/10.1111/j.1469-7793.1999.0791s.x)):
  "13 +/- 6 mV more hyperpolarized than those measured in whole-cell recordings from the same neurones (n = 8)"
  confirmed; the abstract names "mean +/- s.d." at its first plus-minus.
- Excerpts saved: `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1212/P25_fix_pages/pubmed_connector_rereads_2026-12-12.txt`
  (SHA-256 `5a57f35ee369f6b2029cfbfd7e3eb457e40593f72f40435bf69301c5c648df4a`).
- Row 9.154 re-read in `docs/open_decisions.md` (line 264): "a bias shared by everything one method or one laboratory
  measured"; random error "which one shared parameter cannot represent". Substance B1's reading of the row confirmed.
- Not re-read: Kazmi et al. 2026 (closed; the bib note stands in, as in the record). Vazetdinova et al. 2022 and
  reference 42 of Loryan et al. 2022 were not opened; both are named in the record as sources to try.

## Step 3. Changes to the record (34 anchored replacements, each matched exactly once; script and the record as it was
before are in `.../scratchpad/p25fix/apply.py` and `record_before.md`)

All seven findings are fixed in the record; none is answered with a refusal.

1. **Mechanical B1 (inventory section numbers).** Column renamed "Quantity (this record's section 3 subsection)", and a
   paragraph before the table gives the inventory's own numbering from the fourth row on. "(inventory 3.9)" in the last
   row and in section 3.12 was already right and is unchanged.
2. **Mechanical B2 ("Held" column).** Temme 2025, Ryu 2018, Longhi 2011 and Uchimura 2010 now read "yes" with their
   keys (`temme2025influence`, `ryu2018impact`, `longhi2011transil`, `uchimura2010prediction`), each confirmed in
   `docs/references.bib` by PMID. Longhi's PMID 21071520 added to its row.
3. **Substance B1 (within-company figure).** Section 3.1: a new bullet says which Kazmi figure is the row's kind and
   gives the between-laboratory component as about 0.56 to 0.63 (inference, variances assumed to add); the verdict is
   rewritten on it. Option B now says a grouping by laboratory takes the larger figure and that 0.29 belongs to no
   offset. Table row 3.2 and section 3.2 say the Loryan 2013 Table 6 standard deviations are replicate scatter, the
   kind the row excludes, and not a candidate. Section 5 carries the same.
4. **Substance B2 (above 1 percent).** "No sourced figure at all for compounds above 1 percent unbound" removed from the
   3.1 verdict; the PMID 39661123 bullet now gives the medians, the 13 percent (inference) and the 33 percent SD behind
   the limits (inference); the one-sentence summary, the table row, section 5 and option B say that no multi-compound
   SD or interval was read for any part of the range. Section 4's inference that the first branch "may hold above" 1
   percent is withdrawn, with the date and the reason, and the paragraph now reads the evidence as compound-dependent
   on both sides of the line. Not written: the bound fractions of the two anticonvulsants and the penicillin, which no
   source read states (the check's own caution).
5. **Substance B3 (Metsu 2020).** New bullet in 3.1 with Table 1 and the paper's sentence; the ultrafiltration-against-
   dialysis ratio added to the single-compound bullet; the "supported in direction" sentence replaced (direction
   differs between compounds and methods; bearing on ruling C9 stated); table row 3.1, section 5 and section 7 updated;
   "How much was read" now says three full texts.
6. **Substance B4 (resting potential).** Section 3.9 rewritten: Fricker 1999, Vazetdinova 2022 and Kyrozis and Reichling
   1995 added, the verdict reads "candidates exist ...; criterion (b) fails", and the ground that the code's value has
   no recorded method is kept. Table row 3.9, section 5, section 7 (three rows, not held) and section 8 updated. Table
   row 3.3 and the 3.3 verdict now say "no between-laboratory figure found in the sources tried".
7. **Substance B5 (Loryan 2022).** The two attributions removed (table row 3.3; 3.3 verdict). The quotation stays, with
   the sentence it follows quoted beside it and what it does and does not say. Section 5's line reworded. Reference 42
   named in sections 3.3 and 9 as a source to try.

Also: a dated "Corrected after the checks" paragraph at the head of the record. One paragraph of section 5 rewrapped
to 120 columns.

## Step 4. Citations and quotations
- Quotations added (to be checked word for word by the Opus step): from Metsu et al. 2020 full text ("highly bound to
  plasma proteins (> 99%)"; "Accuracy and precision of UF method were 121.5% and 27.2%"; "(mean R_UF/ED_ − 1) × 100";
  "100 + /− 20%"; the "Temperature variations yielded ..." sentence to "p = 0.002)"); from Fricker 1999's abstract (the
  "13 +/- 6 mV" sentence; "mean +/- s.d.; n = 17"); from Vazetdinova 2022's abstract in `consensus_08`; from Kyrozis and
  Reichling 1995's abstract in `consensus_13`; from Loryan et al. 2022's saved full text ("Some companies (21%) ...
  across three rats"; "In this context"; "experimental variability"); from row 9.154 (two fragments).
- Citations added: Fricker, Verheugen and Miles 1999; Vazetdinova et al. 2022; Kyrozis and Reichling 1995. Identifier
  added: PMID 21071520 (Longhi). No existing quotation was altered and no citation removed.
- Owed to the Opus steps: bib entries and licences for the three new works and Metsu; the quotation check of the above.

## Step 5. Noticed and not changed (outside the seven findings)
- PMID 40924145's abstract reads "significantly increased (p < 0.05) the measured unbound fractions for both PHT (range
  14.8-26.3%) and VPA (range 5.7-16.0%)". The record reads the ranges as the size of the increase ("by"); the abstract
  can also be read as the range of the unbound fractions measured. The quotation is word for word; the reading is
  open, and neither check raised it. For the next round.
- The non-blocking findings N1 to N11 of the check of substance and N1, N2 of the mechanical check were not applied,
  except where a blocking fix covered one (N3's "at most 0.29" is now in 3.1).
- No commit. Only the record was edited; it has no table file of its own.
