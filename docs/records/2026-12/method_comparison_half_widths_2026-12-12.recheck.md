# Recheck of the fix to `method_comparison_half_widths_2026-12-12.md` (12 December 2026)

Recheck on Fable 5.2 (`claude-fable-5-2`); no fallback, no classifier stop. It verifies the fix pass
(`method_comparison_half_widths_2026-12-12.fix.progress.md`) against the seven blocking findings of the mechanical
check (`.mech.md`, B1 and B2) and the check of substance (`.check.md`, B1 to B5). It edits nothing but this file and its
log, `method_comparison_half_widths_2026-12-12.recheck.progress.md`. No graph is involved: nothing here is a
measurement on a graph.

**Result: all seven findings are met in the record. None is still blocking.** Four non-blocking points are listed at
the end.

## What was re-read

- The record as fixed (579 lines), the fix log, both checks, the inventory's headings, `docs/references.bib`, row 9.154
  of `docs/open_decisions.md` (line 264).
- Saved pages in the pass folder
  `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1212/P25_pages/`:
  `reader/d014c1cb27c946c4.txt` (Europe PMC abstracts, PMIDs 39661123 and 40924145 among them),
  `pmc_PMC9246790_loryan2022.json`, `consensus_08_ljp_rmp.txt`, `consensus_13_chloride_methods.txt`; and the fix pass's
  excerpt file in `P25_fix_pages/` (its SHA-256 matches the one the log gives).
- Through the PubMed connector, 12 December 2026 (according to PubMed): the full text of Metsu et al. 2020, PMC7378073
  ([DOI](https://doi.org/10.1038/s41598-020-69102-y)), and the abstract of Fricker, Verheugen and Miles 1999, PMID
  10358119 ([DOI](https://doi.org/10.1111/j.1469-7793.1999.0791s.x)).
- Not re-read: Kazmi et al. 2026 (closed; the bib note stands in, as the record says).

## The seven findings

**1. Mechanical B1 (inventory section numbers): met.** The column is headed "Quantity (this record's section 3
subsection)" and a paragraph before the table gives the inventory's numbering. Read against the inventory's headings
(3.1 plasma unbound fraction; 3.2 mouse unbound fractions and Kp,brain; 3.3 Kp,uu,brain; 3.4 therapeutic concentration
and half-life; 3.5 clearance, fraction excreted, blood-to-plasma ratio; 3.6 affinities; 3.7 membrane constants; 3.8
resting pH; 3.9 evidence-model rates; 3.10 expression), every mapping in that paragraph is right, and "it has no 3.11 or
3.12" is right. The last row's "(3.12)" and "(inventory 3.9)" no longer conflict, each being labelled.

**2. Mechanical B2 ("Held" column): met.** `docs/references.bib` holds `temme2025influence` (PMID 40924145, line
18120), `ryu2018impact` (PMID 30362129, line 18100), `longhi2011transil` (PMID 21071520, line 6800) and
`uchimura2010prediction` (PMID 20549836, line 3158); the four rows now read "yes" with those keys. The rows added by
the fix (Metsu 2020, Fricker 1999, Vazetdinova 2022, Kyrozis and Reichling 1995) read "no", and the file holds none of
their DOIs or PMIDs. Section 9 now hands only true "no" rows to the bibliography step.

**3. Substance B1 (which Kazmi figure): met.** Section 3.1 has the bullet "Which of the two Kazmi figures is the row's
kind": the within-company figure (at most 0.29) is replicate scatter and belongs to no offset; the shared
per-laboratory bias is the between-laboratory component, about 0.56 to 0.63, marked as inference with its assumption
(variances add on the log scale). The two fragments quoted from row 9.154 are in the row. Arithmetic rechecked:
sqrt(ln(1.09)) = 0.294, sqrt(ln(1.49)) = 0.631, sqrt(0.63^2 - 0.29^2) = 0.559. The 3.1 verdict and option B follow it
(grouping by laboratory takes "the larger one, about 0.56 to 0.63 ... and not the within-company 0.29"), and option B
adds, correctly, that 0.63 itself includes the scatter. The Loryan 2013 Table 6 standard deviations are named as
replicate scatter, "not a candidate half-width", in table row 3.2, section 3.2 and section 5.

**4. Substance B2 (above 1 percent unbound): met.** The sentence is gone from the 3.1 verdict, the one-sentence summary
and option B; each now says no multi-compound standard deviation or interval was read for any part of the range. The
saved abstract of PMID 39661123 holds the two medians (108.6 and 14.5 mg/L), the bias (43.3%) and the limits (-21% to
108%), and gives both methods at 37 °C; 14.5 / 108.6 = 0.134 and (108 + 21) / (2 x 1.96) = 32.9, both marked as
inference in the record. Section 4's "may hold above" inference is withdrawn with date and reason, and the paragraph
now reads the evidence as compound-dependent on both sides of the line, which is what was read.

**5. Substance B3 (Metsu et al. 2020): met.** Full text re-read. Table 1: equilibrium dialysis 1.56 percent (CV 4.96)
at 25 °C and 0.64 percent (CV 6.61) at 37 °C, n = 5 per condition; the "Temperature variations yielded ..." sentence is
in the Results as the record quotes it; "Accuracy and precision of UF method were 121.5% and 27.2%"; precision is
defined as "(SD/mean R_UF/ED_) × 100"; the patient figures are "m = 0.44 ± 0.06% and m = 0.47 ± 0.22% for ED and UF".
The record's account of the authors' explanation, which the two saved excerpt files do not hold, is in the full text:
"a binding interaction (chelation) between Ca and DTG has been previously described", "ionised Ca was significantly
increased at 25 °C", and the Discussion's hypothesis built on them. The record's reading of the printed accuracy
formula against the "100 + /− 20%" criterion (a mean ratio of about 1.2) is marked as inference and is the reading the
patient figures support. The "supported in direction" sentence is replaced by one that says the sign differs between
compounds and methods and states the bearing on ruling C9's unconfirmed reading. Table row 3.1, sections 5 and 7 and
"How much was read" carry it.

**6. Substance B4 (resting potential): met.** The abstract of Fricker, Verheugen and Miles 1999 reads as quoted ("13
+/- 6 mV more hyperpolarized than those measured in whole-cell recordings from the same neurones (n = 8)"; "mean +/-
s.d.; n = 17"; rat hippocampal slices). `consensus_08` result [5] is Vazetdinova et al. 2022 with the attenuation
sentence; `consensus_13` result [3] is Kyrozis and Reichling 1995 with the driving-force sentence. Section 3.9's
verdict, table row 3.9 and section 5 read "candidates exist ...; criterion (b) fails", the ground that the code's value
has no recorded method is kept, and section 8 says what "not found" means. Table row 3.3 and the 3.3 verdict read "no
between-laboratory figure found in the sources tried". The one remaining "there is no published between-laboratory
figure" (section 3.2) is a quotation of the registration, labelled as such, followed by "this pass found none either".

**7. Substance B5 (Loryan et al. 2022): met.** Both attributions are gone (table row 3.3; 3.3 verdict). In the saved
full text the "where the variability comes from" sentence opens "In this context" and follows directly on "Some
companies (21%) developed acceptance criteria regarding inter-individual variability in K_p,uu,brain_ determined across
three rats", as the record now says, and the record states that the sentence does not speak of laboratories or methods.
"considering experimental variability (42)" is in the text; reference 42 is named as a source to try in sections 3.3
and 9. Section 5's line is reworded to match.

## Non-blocking

- **N1. PMID 40924145, the reading the fix log itself flagged.** The abstract: "significantly increased (p < 0.05) the
  measured unbound fractions for both PHT (range 14.8-26.3%) and VPA (range 5.7-16.0%)". The record writes "by
  14.8-26.3%" and the table "+14.8 to 26.3 percent", which presents one reading (the size of the increase) as the
  source's; the other (the range of fractions measured) is as good a reading of the words. The direction (higher at 37
  °C) holds either way, and so does everything the fix rests on it. What depends on the reading is section 4's "a
  temperature effect that differs in size between two compounds in one study" and the table's two plus figures. A
  marker "read here as the size of the increase; the abstract does not say which" would settle it; the full text is
  closed.
- **N2. Vazetdinova et al. 2022.** The saved text has an en dash in "~10–20%" where the record has a hyphen (for the
  word-for-word step). The saved search also holds more than the abstract: a caption for the paper's Figure 2, paired
  recordings from 32 cells with the difference and the ratio plotted, so the spread the record says to look for in the
  open full text is known to be there.
- **N3. Section 5, "Any between-laboratory figure for the plasma unbound fraction above 1 percent unbound".** PMID
  41803066 in section 3.1 is a two-laboratory comparison (">90% of samples differing by <±25.0%"), a coverage count for
  one compound whose bound fraction no source read states. The sentence is true of figures of a usable kind; "of a
  usable kind" would make it exact.
- **N4. Metsu et al. 2020 supports the record's new sentence in its own words**, which the record does not use: its
  Discussion calls the lower unbound fraction at 37 °C surprising and "contrary to previous observations", citing three
  works. This is further ground for "the sign differs between compounds", not a correction.

Still owed, as the fix log says: the word-for-word check of the added quotations and the bib entries and licences for
Metsu 2020 and the three new works (Opus steps). The non-blocking findings of the two checks were not applied by the
fix and were not rechecked here.
