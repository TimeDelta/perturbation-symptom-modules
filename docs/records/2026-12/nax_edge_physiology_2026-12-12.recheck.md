# Recheck of the corrected record `sources.md` (pass NAX) against the ten blocking findings

12 December 2026. Research step, done on Fable 5.2 (`claude-fable-5-2`, as the system prompt names it); no reply
was stopped and no fallback occurred. Read: `sources.md` in full (821 lines, as corrected at 16:39Z),
`sources.fix.progress.md` in full, and the saved copies named below. Nothing was fetched: every source needed was
already on disk with its sidecar. Nothing but this file and `sources.recheck.progress.md` was written (plus the
checking script `../nax_recheck_tools/allq.py`). Licences were not looked at (Opus work).

## Result

All ten findings are met, and the three places where the fix log answered a finding instead of applying it as
written hold against the sources. **One new error was found in text the correction added**, small and local, and it
is returned as blocking (R1 below). Four notes are not blocking.

## How it was checked

- **Every quotation in the record, not only the changed ones.** `../nax_recheck_tools/allq.py` takes all 141
  distinct quoted strings of `sources.md` and looks for each, with white space and markup removed, in the saved
  pages (`sources_pages/`, `check_pages/`, `fix_pages/`, `matsumoto2015_plain_fix.txt`, the 8 and 12 December page
  folders) and in the repository's documents. Eight are not found: seven are the record quoting itself or its
  earlier version, and one is a code docstring not touched by any finding. No quotation credited to a source is
  missing from its source.
- **The passages behind each finding were then read in context** in the saved copies, as listed per finding.

## Finding by finding

| # | Finding | Verdict | What was read |
|---|---|---|---|
| 1 | Nomura 2019 quotation not word for word | **Met.** Line 296-298 now reads "OVLT neurons projecting to the paraventricular nucleus (PVN) are activated via acid-sensing ion channel 1a (ASIC1a) by H+ ions exported from Nax-positive glial cells", which is the abstract in `sources_pages/0cc63a78c223c36c.txt`. | core record |
| 2 | Words credited to the amendment are not in it | **Met.** 4.2 now quotes "treated as item 37's build as coded treats its other gated pores closed at rest", which is at `docs/preregistration.md:2966`, inside item 37a's amendment of 8 December 2026, later. | repository file |
| 3 | Pointer for the Shimizu 2007 author list leads nowhere | **Met.** 2.1 names Europe PMC's record, saved as `sources_pages/642565d9f6b23d93.txt`; that file holds the nine-author string exactly as the record prints it. The record also says the filed record and `docs/references.bib` hold no entry. | core record |
| 4 | PMC website never tried; sections resting on abstracts need re-reading | **Met, with one residual error (R1).** Section 7 and question 5 state the route, the four full texts and the Watanabe 2000 refusal. 1.2, 2.3 and 3.2 cite the full texts, and what they take from them is there: Grob 2004 (7 of 10 cells; "likely identified"; supraoptic nucleus negative by in situ hybridisation; no loss of function), Berret 2013 (no knockdown, no lowered-sodium step; 11.85 against 13.6 mV), Hiyama 2004 (rescue only through the subfornical organ), Kinsman 2020 (names Nax only in its appraisal of Nomura 2019). The control concentration given for Grob 2004's graded steps is wrong: R1. | four `check_pages/*_plain.txt` |
| 5 | Mouse neurons (Matsumoto 2015); species line not in the sources | **Met.** 1.1 carries the review's "our unpublished data" sentence and a bullet for Matsumoto 2015; 1.2 is "Neurons, in rat and in mouse"; S1 and 1.4 are by region; the open item is narrowed. **The fix log's answer holds:** Nehmé 2012's Table 4 covers the supraoptic and paraventricular nuclei only (NeuN positive in both species); the area postrema is in Table 3, negative for NeuN, GFAP and vimentin in both species, and neurons there are the authors' inference ("strongly suggests"). The check's wording on that point was inexact and the record is right. | `f7c0b3c0_plain.txt`, `matsumoto2015_plain_fix.txt`, `1cf03d17_plain.txt` |
| 6 | Neuro-2a disagreement misstated | **Met.** Caution (iii), the 3.2 table, 3.3, S3, the 4.2 option (c) row, the paragraph on conduction at rest, open item 6 and question 6 all carry Matsumoto 2015's three tested conditions, its references 22, 23 and 25 (checked in its reference list: Berret 2014, Nehmé 2012, Tremblay 2011) and "were not derived from Na x". "Under the same differentiation" is exact: Berret 2014 differentiates by 48 h in serum-free medium, and serum-depleted medium is one of Matsumoto's three conditions. | `matsumoto2015_plain_fix.txt`, `fd64b40b_plain.txt` |
| 7 | "Three neuronal preparations from three laboratories" | **Met.** The count survives only as dated history (line 355). S2, S4, the close of 2.3, both 4.2 rows and 4.4 (1) give one central preparation with loss of function, one peripheral cultured preparation with a partial effect, and the median preoptic neurons without loss of function and contested. **The fix log's answer holds:** the supraoptic knockdown is now read in full from PubMed Central's own page (sidecar: `https://pmc.ncbi.nlm.nih.gov/articles/PMC10711705/`, 16:37:10Z, status 200), and the numbers the record gives are in it (−4.30 against −18.38 pA at +15 mM, acute slices two to three weeks after injection, protein 36% lower, a commercial antibody), so "measured, read in full" is the right grade. | `fix_pages/6831f84c32cf2a87_plain.txt`, `97148354_plain.txt` |
| 8 | 4.4 (2) wrong: a wild-type result stands against sodium-only | **Met.** Flag 1 quotes the rubidium and caesium sentences and the absence of reversal potentials (all in Matsumoto 2015's discussion, read in context), marks the Laval data as resting on a disputed attribution and "G Na" as a name; 4.4 (2) calls sodium-only a choice for want of a ratio, a reason of coverage and convention; question 4 asks about a mixed class. **The fix log's answer holds:** in the paper's own solutions the sodium equilibrium potential is 19.9 mV and the measured 17.5 ± 2.5 mV is not different from it (p = 0.3534), so the check's expectation that 17.5 mV lay far from it was wrong. The solutions are as the record reads them, and its Goldman-Hodgkin-Katz arithmetic was recomputed here and is right (17.3, 15.8 and 12.5 mV for ratios 0.3, 0.5 and 1; RT/F 25.24 mV). See note N2. | `matsumoto2015_plain_fix.txt`, `fix_pages/6831f84c32cf2a87_plain.txt` |
| 9 | "No second human source was found" without a search | **Met.** 1.3 reports the search with its queries and counts, Gorter et al. 2010 as a second, independent human source held as an abstract (its sentences are in the saved abstract), the Atlas tissue pages, and the autoantibody cases as indirect. No absence is now reported: the human hypothalamus atlas is named as not done, and Gorter in full as refused by the publisher and put to the owner (question 5). Both stay open work, stated as such. | `fix_pages/` abstracts and pages |
| 10 | Sampling of the human dataset "not known" | **Met.** 1.3 quotes the two repository records (both sentences are in the files named), states that the 113 dissections are the sampling and that the Siletti aggregate cannot be a second source; 4.3 and question 1 follow. `siletti_tissues.out` lists 113 tissue attributes and no circumventricular organ. | repository files, trace output |

## Still blocking

**R1 (under finding 4; a wrong statement of a source, in text the correction added).** Section 3.2, the note
"Grob et al. 2004 in full adds a native-cell response to lowered sodium" (`sources.md` lines 427-432), says the
graded steps were "iso-osmotic solutions of 142, 130 and 100 mM NaCl against a control of 145 mM" and that they
"reach close to the baseline". The paper gives the control for those steps as 150 mM: Figure 3's legend, "a
reduction of 8, 20, and 50 mM in the [Na+]out compared with regular aCSF (150 mM)"; the Results, "Decreasing
[Na+]out from 150 to 100 mM" and "[Na+]out at 150 mM, the standard concentration"; the Discussion, "a physiological
reduction of ∼5% in aCSF [Na+] (150-142 mM NaCl)". Only the Methods give 145: the perfusing solution holds "145
NaCl ... pH 7.4 with 10 NaOH". So by the paper's own account the smallest step is 8 mM, not 3 mM, and "close to the
baseline" overstates it. The same 145 is in the 3.2 table row for the median preoptic neurons ("in slices at 145 mM
NaCl, lowering sodium to 100 mM"), where it follows the Methods and is defensible, but it should carry the paper's
150 beside it. (The substance check's note N4 had the same 145, so the correction inherited it.)
*Fix:* in the note, give the control as the paper does (150 mM; reductions of 8, 20 and 50 mM, the smallest about
5%) and record that the Methods list 145 mM NaCl with 10 mM NaOH for the perfusing solution; drop or soften "reach
close to the baseline"; add the 150 to the table row. No conclusion of the record changes: the response is still
graded, in native tissue, in both directions, without loss of function and with a contested identity.

## Not blocking

- **N1.** 3.3's first bullet says the knockdown-backed current runs "from steps of +3 mM upward". The knockdown was
  tested at the +15 mM ramp only; the +3, +4 and +9 mM responses are from cells without it. Better: a
  sodium-evoked current from +3 mM upward, shown to depend on Nax by knockdown at +15 mM.
- **N2.** Flag 1 ("with the knockdown behind it") and 4.4 (2) ("the knockdown-sensitive current ... reverses at the
  sodium equilibrium potential") join two experiments. The reversal potential was measured in isolated cells on the
  current evoked by a +72 mM step; the knockdown was done in slices at +15 mM, and it left about a quarter of the
  current. The authors treat it as one current; the record should say the reversal was not measured on the
  knockdown-sensitive part separately. The arithmetic also leaves out the TEA in both solutions (5 mM inside, 10 mM
  outside), which the record's "to be checked before it is relied on" covers.
- **N3.** S2 says of Shimizu et al. 2007 that its full text "could not be read by any permitted route"; section 2.1
  lists the routes tried. "By any route tried" is the exact wording, as open item 7 already has it.
- **N4.** Left open by the correction and said so there: the earlier checks' other non-blocking notes; licences of
  every added work and page (Opus work); `docs/references.bib` entries; the four added rows' fields not yet confirmed
  against a second index; Gorter et al. 2010 in full; a human hypothalamus single-cell atlas. Line 320 gives Kinsman
  et al. 2020's affiliations as "Pittsburgh and Penn State" where the fix log found a third (Delaware).

## Wording

The word the owner asked not to be used does not occur in `sources.md` or in this file.
