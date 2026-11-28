# Check of the item 37e pass ([P 7] Hill coefficients, [P 8] shares), 28 November 2026

Status: a record of the independent Fable check of 28 November 2026 of the Fable pass of 27 November 2026 for
amendment item 37e ([P 7] and [P 8]). Nothing in it is ruled; its questions are the owner's. The pass's and the
check's saved pages, the checked values table (`values.checked.csv`) and the check's progress log and working files
are in `data/raw/public_pages/fable_passes_2026-11-27/item37e/`, the check's own files in its `check_2026-11-28/`
folder, which git does not track; the relative paths below are relative to that folder (`../` is the pass's). The text
is the check's `check.md` as it wrote it, apart from the model's version name and the corrections marked "(corrected
on commit)". An independent quote check of 28 November 2026
(`data/raw/public_pages/fable_2026-11-28/quote_check_item37e_check.md`, with its progress log beside it) compared the
check's 137 quotations and its 29 bibliography entries with the saved copies. Every quotation that cites a saved copy
is verbatim in it, apart from white space and subscript rendering, the Sexton 2021 supplement values are as reported,
and every bibliography entry matches the saved Europe PMC records on PMID, DOI, volume, issue, pages and authors. It
found two errors of place or condition, neither changing a value: row 34's Amarillo et al. 2008 quotation is in the
legend of Fig. 4E, not 5E (in `values.checked.csv` and `progress.md`, left there), and row 35's patches were at 31-33
°C by Kanold and Manis's Methods, not 34 °C (corrected on commit in the table of added rows and in section 5). Two
small wording faults in this text are corrected on commit: "no occurrence of the word" (row 18; "junction" occurs
once, in "neuromuscular junctions") and "numbers not read" (row 12), which shortens the pass's words. Left as the
check wrote them: transliterations and stale `where_read` cells of rows 8, 12 and 13 of `values.checked.csv`, and the
check's `report.md`, which says 37e is named only in row 9.136 (row 9.153 also names it). In the bibliography,
corrected in `docs/references.bib`: the en dash of the Buisson 1996 quotation, the copies named for the Wlodarczyk
2013 and Serrano 1999 abstract sentences, and the year of `mortensen2012gaba`, now 2011 as PubMed and Europe PMC date
the issue; the titles' typography and the journals without their MEDLINE subtitles are differences of form and are
left. Not verifiable from the saved copies: the raw PubMed connector output (only the check's transcription is saved),
so also the PubMed side of the titles and authors, and the row 8 "PubMed abstract verbatim", which holds in the Europe
PMC record.

Model: Fable throughout. Nothing in the repository and nothing in the pass's own files was edited.
The pass is `fable_passes_2026-11-27/item37e/` (report.md, report.progress.md, values.csv, pages/, text/); this
check is its subfolder `check_2026-11-28/`: `check.md` (this file), `values.checked.csv` (the pass's 33 rows with
`check_verdict` and `check_change`, and five rows added), `report.md`, `progress.md`, `bib_entries.bib` (29 entries),
`pages/` (every page read by the check), `text/`, `work/` (the redone derivations, the unpacked supplement),
`scripts/`. "Pass pages" below are the pass's `pages/`; "check pages" are this folder's.

No number here was measured on a graph, so no graph version attaches to any value.

## Summary

- **Quotations.** 21 of the 33 quotations are in the saved copy named, verbatim. Eleven are table cells the pass
  paraphrased into a sentence; every cell was found in the saved table with the value given. One (row 8, Buisson
  1996) had no saved copy at all; it was re-read and is verbatim. No quotation is wrong.
- **Derivations.** All 16 shares in `derivation_noninactivated.txt` reproduce to three decimals
  (`work/rederivation.txt`). One bracket was loose (row 20).
- **One row is wrong in substance: row 7 (P2X2).** The Hill coefficient 2.3 is from a single channel in a
  **Xenopus oocyte** patch, not from HEK cells; the pass's report lists it as the HEK value used under ruling 6.
- **One citation is wrong: Pierce et al. 2019 is Sci Rep 9:15997**, not 9:15880 (rows 3 and 11).
- **Three of the pass's remaining items are closed**, and one partly: Sexton 2021 Supplementary Table 1 (the
  spontaneous share of eleven isoforms in HEK); the GABA-A Hill coefficients of Mortensen 2010 and Picton and Fisher
  2007 (both turn out not to be HEK); a native A-type Kv midpoint with a slope (two cell types, neither forebrain).
  Four abstract-only rows are now read in full or have a full-text second source.
- **The new readings add a contradiction**: the same laboratory reports the Hill coefficient of α4β3δ as 1.1
  (Mortensen 2010, L-tk cells) and 0.5 (Sexton 2021, HEK), and of α4β3γ2 as 1.5 and 0.8.
- **Peer review.** All 29 papers are journal articles (PubMed and Europe PMC publication types); none is a
  preprint, so the 18-month rule excludes nothing. Chemin et al. 2026 is in Brain 149(2):680-694, read as the
  author manuscript in PMC.

## 1. Verdict per row of values.csv

"Holds" means the value, the quotation and the place cited were found as stated in the saved copy.

| Row | Entity, value | Verdict | Evidence |
|---|---|---|---|
| 1 | GABA-A α4β3δ, Hill 0.5 ± 0.02 (n 9) | **holds**; second source added, which **disagrees** | Verbatim in pass pages 392901d2500fd052.txt (Fig. 4b legend). Source Data sheet "Fig 4": per-cell nH 0.63, 0.57, 0.45, 0.59, 0.53, 0.53, 0.44, 0.46, 0.51, mean 0.52. Species filled: "All cells were transfected with equal amounts of mouse GABAAR subunit cDNA". Mortensen 2010 Table 1 gives 1.1 ± 0.05 for α4β3δ in L-tk cells. |
| 2 | GABA-A α4β3γ2L, Hill 0.8 ± 0.03 (n 5) | **holds**; second source added, which **disagrees** | Verbatim, Fig. 4d legend. Mortensen 2010: α4β3γ2 nH 1.5 ± 0.16. Picton and Fisher 2007 bracket it at 0.97 to 1.35. |
| 3 | GABA-A α4β2δ, Hill 0.80 ± 0.09, oocytes | **holds**; **citation corrected** | Verbatim in pass pages 5f8c48d8f8398e8e.txt. PubMed and Europe PMC: Sci Rep 2019;9(1):15997. |
| 4 | 5-HT3A, Hill 3.0 (n 12) | **holds** | Verbatim in pass pages 4c34d93db72460fa.html; 23 °C, 0.25 mM Ca and Mg, murine, and the "1.7-2.7" sentence all found. |
| 5 | Glycine receptor α1β, Hill 3.4 (3.1-3.7) | **holds** | Verbatim in pass pages 7a6416e2b573ff0f.html; rat, cell-attached, and the "1.8-3.0 ... Most previous values" sentence found. |
| 6 | Glycine receptor, native, Hill 1.7 | **holds** | Verbatim in pass pages 604e1cddfd51ce72.html; -50 mV found. |
| 7 | P2X2, Hill 2.3 | **corrected** (preparation) | Quotation verbatim, but pass text/PMC2222910.txt: "We were unsuccessful in obtaining outside-out patches containing only a single P2X2 channel when the receptor was expressed in HEK 293 cells. However, we were able to obtain patches with a single channel from Xenopus oocytes"; Fig. 4 legend: "P2X2 receptors expressed in Xenopus oocytes". An oocyte, single-channel value. |
| 8 | Nicotinic α4β2, Hill 1.2 | **holds**; upgraded to full text | The pass kept no copy. Re-read: PubMed abstract verbatim; full text on PMC (check pages 670317f4340be538.html), Results: "an apparent half-effective concentration (EC50) of 3 μm and a Hill coefficient of 1.2 (Fig. 2B)"; room temperature, -100 mV. |
| 9 | GABA-A γ2 isoforms, no spontaneous activity (Mortensen 2012) | **holds**; disagreement now quantified | Verbatim. Sexton Supplementary Table 1: α1β3γ2L 1.5 ± 0.3 %, α5β3γ2L 4.0 ± 1.1 %, α4β3γ2L 0.67 ± 0.11 %. Mortensen used γ2S and 1 mM picrotoxin, Sexton γ2L and 100 µM. |
| 10 | GABA-A α3β3ε, 24 ± 5 % (n 8) | **holds** | Verbatim; "Of all the 18 GABAA receptor isoforms" found. |
| 11 | GABA-A α4β2δ, constitutive Popen 0.13 ± 0.09, oocytes | **holds**; citation corrected | Verbatim. HEK counterpart now read: α4β2δ ISpont 0.02 ± 0.02 % (n 6). |
| 12 | GABA-A β3 against β2, "numbers in Supplementary Table 1, not read" (corrected on commit from "numbers not read", which shortened the pass's words) | **corrected: completed** | Supplementary Table 1 read (check pages ae336882b042d1b7.txt, a zip from Europe PMC; extracted text beside it). Values in section 2. |
| 13 | GABA-A native tonic current (Wlodarczyk 2013) | **holds**; upgraded to full text | Abstract sentence verbatim in pass pages d4d349e0796f081a.txt. Full text read (check pages 8b00dccb74b89525.html): 32-34 °C, -70 mV, picrotoxin 11.9 ± 1.5 pA. Still no open probability as a share of the ceiling. |
| 14-17 | Nav1.1, 1.2, 1.3, 1.6 (Qiao 2014): 0.917, 0.922, 0.915, 0.811 | **hold** | Table 1 cells found in pass text/PMC3925043.txt (-59.4 ± 0.9/-5.5 ± 0.3; -60.5 ± 0.8/-4.9 ± 0.1; -58.6 ± 0.5/-5.9 ± 0.1; -64.3 ± 0.5/-5.7 ± 0.1); the junction-potential sentence verbatim; shares and the 8.5 mV variants (0.702, 0.676, 0.718, 0.491) reproduce. |
| 18 | Nav1.6 rat (He and Soderlund): 0.646; 0.816 with β1 | **holds** | Table 3 rows and Table 4 (-53.4, -74.3) found in pass text/PMC3880341.txt; shares reproduce. The text does not mention a junction potential (the word occurs only in "neuromuscular junctions"; corrected on commit from "no occurrence of the word"), so "not extracted" becomes "not stated". |
| 19 | Cav3.2 native human DRG: 0.42; 60.1 % at -70 mV | **holds**; one note added | Verbatim. The paper's fit gives 66.5 % inactivated at -70 mV against its measured 60.1 %; interpolating the measured points gives 53 % at -72.6 mV (available 0.47). |
| 20 | Cav3.1 (Serrano 1999), "about 0.2 to 0.3" | **corrected** (bracket) | Quotation verbatim. With V1/2 -80 and the stated k of 5 to 7 mV the share is 0.19 to 0.26. The abstract adds "V(1/2) = -82 mV" (0.13 to 0.21). Still no quoted slope: not a sourced share. |
| 21-23 | Cav3.1, 3.2, 3.3 (Chemin 2002): 0.428, 0.381, 0.613 | **hold** | Table 1 cells found in pass text/PMC2290209.txt; ~25 °C; shares reproduce. The Methods paragraph, read whole, does not mention a junction potential. |
| 24-25 | Nav native basket cell 0.894, CA1 pyramidal 0.712 | **hold** (abstract only) | Verbatim in pass pages 950e5787c1064020.html and in PubMed; order "BCs and PCs ... respectively" confirmed. |
| 26 | NMDA GluN1/GluN2A glycine site: 1.37 ± 0.05; 1.37 ± 0.03 | **holds**; where_read corrected | Table 1 cells found. The file the row names (9b52e62880baf47f.txt) is a search record; the full text is pass pages c4590f9e73dddb40.txt. |
| 27 | GluN1/GluN2B: 1.18 ± 0.05; 1.20 ± 0.03 | **holds** | Table 1 cells found. |
| 28 | GluN1/GluN3A glycine: 1.26 ± 0.24 (n 5) | **holds**; now fully in the saved copy | Table 2 of the saved XML holds "1.26 ± 0.24" and n 5; the row no longer rests on the Consensus excerpt. |
| 29 | GABA-A α1β2γ2S 1.6; α3β2γ2S 1.5 (Gingrich 1995) | **holds** (abstract only); second sources added | Verbatim in pass pages 0ac40977c9780ab7.txt. PMC1156777 holds the summary only (scan). Mortensen 2010 α1β3γ2 1.4; Picton and Fisher α1β3γ2L 1.35. |
| 30 | GABA-A native, 95.3 ± 1.2 % of charge (O'Neill 2018) | **holds** | Both passages verbatim in pass pages 5ad441df5844a8b7.txt; 33 °C, -70 mV. |
| 31 | A-type Kv, CA1 interneurons, midpoint -71 mV | **holds** as quoted | Verbatim. Its gap (no slope) is now filled for two other cell types: rows 34 and 35. |
| 32 | Nicotinic α7, not sourced | **holds** | Abstract sentences verbatim (Gopalakrishnan; Papke and Thinschmidt). Two more searches by the check found no HEK value. |
| 33 | 5-HT3AB spontaneous opening | **holds**; preparation corrected | Verbatim. The same abstract names the preparation ("human embryonic kidney (HEK) 293 cells") and the size ("a low level of constitutive ... activity"), which the row had as "not in abstract". |

Count: 28 hold as written or with additions only; 3 corrected (7, 12, 20); 2 hold with a corrected citation
(3, 11). None fails; none is unverifiable.

## 2. Corrections

1. **Row 7, P2X2: oocyte, single channel.** Under 37e ("a Hill coefficient or an EC50 comes from HEK cells rather
   than oocytes ..., the oocyte values staying recorded beside the rows") 2.3 is the value recorded beside, and the
   HEK value for P2X2 is missing. Two Europe PMC searches found no HEK macroscopic value in an abstract.
   The pass's sentence "Every other row of this table is macroscopic" is also wrong because of this row.
2. **Rows 3 and 11: Pierce et al. 2019, Sci Rep 9:15997.**
3. **Row 12: Sexton 2021 Supplementary Table 1**, "Spontaneous activity of wild-type and mutant GABAARs", ISpont
   (%), "Values are mean ± SEM for n cells", HEK cells, mouse subunits, 20 °C:

   | Isoform | ISpont (%) | n |
   |---|---|---|
   | α4β3δ | 19 ± 2 | 27 |
   | α6β3δ | 15 ± 4 | 21 |
   | α5β3γ2L | 4.0 ± 1.1 | 9 |
   | α1β3γ2L | 1.5 ± 0.3 | 6 |
   | α4β3γ2L | 0.67 ± 0.11 | 10 |
   | α1β3δ | 0.49 ± 0.10 | 7 |
   | α5β2γ2L | 0.27 ± 0.15 | 7 |
   | α6β2δ | 0.17 ± 0.13 | 7 |
   | α4β1δ | 0.16 ± 0.06 | 8 |
   | α1β2γ2L | 0.13 ± 0.04 | 7 |
   | α4β2δ | 0.02 ± 0.02 | 6 |

   ISpont is the picrotoxin-sensitive current over (maximal GABA current + picrotoxin-sensitive current): a share
   of the ceiling, which is what "rest = spontaneous + agonist-driven" needs. So the pass's statement that "no row
   gives the spontaneous open probability of a native or HEK population as a share of its ceiling" no longer
   holds for these eleven. The paper's own caution: GABA is a partial agonist at δ receptors, so the δ shares are
   overstated; with THIP the α4β3δ share shows "a small reduction" (the number is in Fig. 1d, not in the text).
4. **Row 20**: 0.19 to 0.26, not "about 0.2 to 0.3"; still not a sourced share.
5. **Rows 26 and 28**: where_read points at the full text; row 28 is confirmed in it.
6. **Row 33**: preparation is HEK 293, by the abstract.
7. **Rows 8 and 13**: abstract-only becomes full text.
8. **In the pass's report, not in a row**: Mortensen 2010 and Picton and Fisher 2007 are described as HEK sources.
   Their concentration-response curves are from mouse fibroblasts (L-tk and L929); each used HEK cells only for
   other experiments. Hansen 2014's concentration-response data are from oocytes and it holds no glutamate-site
   Hill coefficient in HEK.

### Rows added (34 to 38 of values.checked.csv)

| Row | Entity | Value | Source, preparation |
|---|---|---|---|
| 34 | A-type Kv, native, cerebellar granule cells | available 0.449 and 0.169 (V1/2 -74 and -82 mV, k 6.9 and 5.9 mV) | Amarillo et al. 2008, mouse slices, 22-24 °C, 10 mV junction potential corrected; full text |
| 35 | A-type Kv (fast component), native, dorsal cochlear nucleus pyramidal cells | 0.036 (patches: -89.1 ± 12.5 mV, z -5.23 ± 3.51, slices superfused "at 31–33°C" by the Methods; corrected on commit from 34 °C, which the paper gives for its recovery measurements and its F/RT factor); 0.267 (isolated cells: -81 ± 17 mV, z -3.0 ± 1.7, 22 °C) | Kanold and Manis 1999, rat, -12 mV junction potential corrected; full text |
| 36 | Kv4.2 recombinant, no KChIP | 0.846 alone; 0.622 with DPP10; 0.585 with DPP6-S | Jerng et al. 2004, **oocytes**; recorded beside |
| 37 | GABA-A α1β3γ2, α4β3γ2, α4β3δ, Hill | 1.4 ± 0.16; 1.5 ± 0.16; 1.1 ± 0.05 | Mortensen et al. 2010 Table 1, human receptors in mouse L-tk cells; full text |
| 38 | GABA-A α1-6 β3γ2L, Hill | 0.97 (α6) to 1.35 (α1) | Picton and Fisher 2007, L929 fibroblasts; full text |

## 3. Derivations redone

`scripts/rederive.py` gives every share of the pass again: h = 1/(1 + exp((-72.6 - Vh)/k)). Also redone: 0.91 µM
over 20 nM is 45.5 (the "45-fold"); the 5 mV sensitivity (0.10 for Nav1.1, 0.17 for Nav1.6: the pass's "about 0.1
to 0.2"); He and Soderlund's Table 4 spread, 0.44 to 0.95 with k 6.5. For the new rows, k from the gating charge is
1/(z·F/RT) with the paper's own F/RT (0.038 per mV at 34 °C, 0.04 at 22 °C). The direction of Qiao's 8.5 mV
junction-potential shift is, as the pass says, an assumption: the paper gives the size and not the sign.

## 4. Second sources (CLAUDE.md, manual curation)

Rows with two independent sources read, after the check:

| Population | Sources | Agree? |
|---|---|---|
| GABA-A α1 with γ2, Hill | Gingrich 1995 (1.6, β2, HEK); Mortensen 2010 (1.4, β3, L-tk); Picton and Fisher 2007 (1.35, β3, L929) | yes |
| GABA-A α4β3γ2, Hill | Sexton 2021 (0.8, HEK); Mortensen 2010 (1.5, L-tk) | **no**; one laboratory, so not independent either |
| GABA-A α4β3δ, Hill | Sexton 2021 (0.5, HEK); Mortensen 2010 (1.1, L-tk) | **no**; one laboratory |
| Glycine receptor, Hill | Burzomato 2004 (3.4, single channel); Jiang 2009 (1.7, native, macroscopic) | **no**, by method |
| Nav1.6, share | Qiao 2014 (0.811); He and Soderlund 2014 (0.646; 0.816 with β1) | no for α alone |
| Cav3.2, share | Chemin 2002 (0.381, HEK); Chemin 2026 (0.42, native DRG) | yes; one laboratory |
| Cav3.3, share | Chemin 2002 (0.613); Klöckner 1999 abstract ("No differences") | no |
| A-type Kv, share | Amarillo 2008 (0.45, 0.17); Kanold and Manis 1999 (0.04, 0.27) | no, across cell types |
| GABA-A spontaneous share, γ2 isoforms | Mortensen 2012 (none); Sexton 2021 (0.13 to 4.0 %) | partly; one laboratory |
| GABA-A α4β2δ spontaneous | Sexton 2021 (0.02 %, HEK); Pierce 2019 (Popen 0.13, oocytes) | **no** |
| GABA-A native tonic current | Wlodarczyk 2013; O'Neill 2018; Sexton 2021 (neurons) | yes, qualitatively; the first two share a laboratory |

**Still on one source**, each tried as stated: α3β2γ2S Hill (Gingrich abstract; Picton and Fisher give α3 only
inside a range); 5-HT3A Hill (Mott; the 1.7-2.7 of earlier papers is second-hand); α4β2 nicotinic Hill (Buisson);
P2X2 Hill (Ding and Sachs, oocytes); NMDA glycine-site Hill (Skrenkova; its own neuron value 1.15 ± 0.05 is not
independent); α3β3ε spontaneous share (Mortensen 2012); Nav1.1, 1.2, 1.3 (Qiao; the native Martina and Jonas values
are a check, not a per-isoform source); Cav3.1 (Chemin 2002; Serrano gives a midpoint 6 to 8 mV more negative and
no slope); the spontaneous shares of Sexton's δ isoforms (one laboratory).

## 5. Is each value what 37e asks for?

- **Preparation (ruling 6, HEK over oocytes).** HEK: rows 1, 2, 4, 5, 8, 9, 10, 12, 14-18, 21-23, 26-29, 33.
  Oocytes, recorded beside: 3, 11, **7** (corrected), 36. Other mammalian lines (fibroblasts), which the ruling
  does not name: 37, 38. Native: 6, 13, 19, 24, 25, 30, 31, 34, 35. Whether a fibroblast value counts as "HEK"
  for the uniform-method rule, and whether the ruling reaches gating curves, are the owner's to say.
- **Method.** The Hill rows are macroscopic peak or steady-state currents except rows 5 and 7 (single-channel open
  probability), which are method-dependent against the rest. Row 28 is a peak, rows 26 and 27 steady state.
- **Species.** Human: 3, 8, 11, 14-17, 19, 21-23, 26-28, 37. Mouse: 1, 2, 4, 12, 34. Rat: 5, 6, 18, 24, 25, 29,
  30, 31, 35, 38. The sub-item sets no species preference.
- **Potential.** Every share is evaluated at -72.6 mV. The sources' own junction-potential handling: Qiao, 8.5 mV
  calculated and not corrected; Amarillo, 10 mV corrected; Kanold and Manis, -12 mV corrected; He and Soderlund,
  Chemin 2002, Chemin 2026: not stated in the text; Martina and Jonas: body unread (scan).
- **Temperature.** Every recombinant value whose temperature was extracted is at room temperature (20 to 27 °C;
  Pierce 2019 and Mortensen 2010, 2012 not extracted); native rows 13, 30 and 35
  (patches) are at 31 to 34 °C (corrected on commit from 32 to 34 °C: row 35's slices were at 31-33 °C).
- **Units.** Hill coefficients dimensionless; shares as fractions; Sexton's ISpont in per cent of the total range;
  Pierce's 0.13 an open probability on a GABA + propofol scale. The last two are not the same measure.
- **What 37e needs that is still not found**: see section 7.

## 6. Where the sources contradict the draft or the record

1. **"α4β2δ at 27.5 (HEK, Sexton et al. 2021) over 0.16 (oocytes, Pierce et al. 2019)"**
   (`docs/item37_rulings_draft_2026-11-13.md`, line 526). Neither number is a reported value for α4β2δ in either
   paper, main text or supplement. Sexton reports no concentration-response curve for α4β2δ at all, only its ISpont
   of 0.02 ± 0.02 %. Pierce's 0.16 is "cpropofol = 0.16 ± 0.01". Arithmetic that fits, offered as a guess only:
   0.16 = 20 nM / 125 nM (Pierce's EC50 over an ambient GABA of 0.125 µM), which would make both numbers headrooms
   K/C from the earlier pass; if so the 27.5 would not rest on Sexton. The earlier pass's file is not on this
   machine.
2. **"72 per cent of Cav3" inactivated** (line 434): the sources read give 57, 62 and 39 per cent (Chemin 2002) and
   58 per cent (Chemin 2026). Not reproduced.
3. **"49 to 79 per cent of A-type Kv"**: the sourced pairs give 55 and 83 per cent (Amarillo), 73 and 96 per cent
   (Kanold and Manis). Same direction, not the same range; source of the draft's range still unidentified.
4. **The draft's reason for sourcing Hill coefficients** ("understates the headroom by (K/C)^(n-1) at C below K")
   assumes n above 1. Sexton's two α4 coefficients are below 1 and Mortensen 2010's are above 1 for the same
   receptors. For the extrasynaptic receptors the sign of the correction therefore depends on which paper is taken.
5. **37e: "a Hill coefficient or an EC50 comes from HEK cells rather than oocytes"**: for P2X2 no HEK value is
   sourced.
6. **The Mortensen 2012 EC50 set the GABA-A rows use**: for α4β3γ2 it gives 2.1 µM, as does Mortensen 2010;
   Sexton 2021 gives 14 µM (γ2L) and Picton and Fisher 10.6 µM (γ2L, L929). For α4β3δ: 1.7 µM (2012), 0.35 µM
   (2010), 0.4 µM (2021). Recorded, not settled.

## 7. What remains

**Closed by this check**: Sexton Supplementary Table 1 (pass item 2); Mortensen 2010 and Picton and Fisher 2007
read (item 1, though neither is HEK and α2, α3, α5 get only a bracket); Jerng 2004 read and a native A-type
midpoint with slope found (item 4, in part); full texts of Buisson 1996 and Wlodarczyk 2013; junction-potential
handling of He and Soderlund and Chemin 2002 established as not stated (item 3, in part).

**For a further pass**, in order of reach:
1. A HEK Hill coefficient for P2X2 (Clyne et al. 2003, PMID 12604087, and Brake et al. 1994 are candidates, both
   probably oocytes), and for α7, P2X4, P2X7, ASIC, 5-HT3AB, α3β4.
2. HEK Hill coefficients for GABA-A α2, α3, α5, α6 with γ2, and for α4β2δ and α6β3δ: still none individually.
3. A-type Kv in a forebrain neuron (Hoffman et al. 1997, CA1 dendrites, unread) and Kv4.2 with KChIP in a
   mammalian line; Cav1, Cav2, Kv1.4, Kv3.4.
4. NMDA glutamate-site Hill coefficient in HEK; AMPA and kainate.
5. Martina and Jonas 1997 body (scan in PMC): temperature and junction potential.
6. The spontaneous share of 5-HT3A, glycine, nicotinic, NMDA and P2X receptors: none sourced; each keeps
   agonist-only rest, stated.
7. Second sources for the single-source rows listed in section 4.
8. The source of the draft's 72 per cent, 49 to 79 per cent, 27.5 and 0.16: needs
   `headroom_channels_pools_2026-11-17.md`, which is not on this machine.
9. Which populations each row reaches on graph v5, and the check of the entity list against the 52-population
   table: v5 is not on this machine and v0.4 was not substituted.

**For the owner**:
1. Row 7 and ruling 6: P2X2 has only an oocyte value. Keep n = 1 with that stated, or use the oocyte 2.3 until a
   HEK value is found?
2. The α4 Hill coefficients: Sexton 2021 (HEK, 0.5 and 0.8) or Mortensen 2010 (L-tk, 1.1 and 1.5)? By the letter
   of ruling 6 the HEK values are used; they are below 1, which reverses the correction the ruling was made for.
3. Does "HEK over oocytes" extend to (a) other mammalian cell lines, and (b) gating curves (row 36)?
4. The draft's "27.5 over 0.16" is not in the papers it names; the sentence needs the earlier pass's file or a
   correction.
5. Sexton's ISpont is a share of the GABA-defined ceiling and is overstated for δ receptors by the paper's own
   account; the THIP-normalised number is in a figure only.
6. The PMC pages that answered a human check to the pass on 27 November were requested again on 28 November and
   answered normally. Nothing was solved or routed round; if a second plain request a day later is not what
   "a refusal by the site is respected" allows, rows 8, 13, 34, 37 and 38 rest on it and should be set aside.
