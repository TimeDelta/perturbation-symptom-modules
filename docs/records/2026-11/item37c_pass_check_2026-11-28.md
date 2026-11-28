# Independent check of the item 37c pass ([P 3] each population's Pf; [P 4] P_Ca/P_Na and the re-derived rows)

Status: a record of the independent Fable check of 28 November 2026 of the Fable pass of 27 November 2026 for
amendment item 37c ([P 3] and [P 4]). Nothing in it is ruled; its questions are the owner's. The pass's and the
check's saved pages, the checked values table (`values.checked.csv`) and the check's progress log and working files
are in `data/raw/public_pages/fable_passes_2026-11-27/item37c/`, the check's own files in its `check_2026-11-28/`
folder, which git does not track; the relative paths below are relative to that folder (`../` is the pass's). The text
is the check's `check.md` as it wrote it, apart from the model's version name, the scratchpad paths, which now name
the folder above, a backslash in Schneggenburger's `[Ca]\(o)` that keeps it from rendering as a link, and the
corrections marked "(corrected on commit)". An independent quote check of 28 November 2026
(`data/raw/public_pages/fable_2026-11-28/quote_check_item37c_check.md`, with its progress log beside it) compared the
check's 143 quotations and its 26 bibliography entries with the saved copies. No source is misquoted and no value
changes; every saved copy matches its SHA-256 and every bibliography field agrees with the saved Europe PMC records.
It found six small faults. Four are in this text and are corrected on commit: "twofold disagreement" put in quotation
marks as the pass's phrase (sections 1 and 3.1); a remark about -56 mV attributed to the pass, which it did not make
(section 3.1); "HEPES.CsOH", which the source prints with a middle dot (section 3.2); and section 3.5's setting of
tagged P2X2 "against" untagged, which leaves out the source's own statement that the two do not differ (section 3.5,
where the table note on the two studies' locations is added). Left in the ignored files as the check wrote them: the
stale `where_read` of row 6, and rows 26 and 63, of `values.checked.csv`, and two file names in `progress.md` that do
not exist. Not verifiable from the saved copies: the PubMed side of every bibliography note and of every "confirmed in
the PubMed record" (no raw PubMed record is saved); the Launay et al. 2002 quotation of row 45 (no saved copy here; it
is verbatim in `docs/membrane_potential_constants.md` and in the note of `launay2002trpm4`); the publication type of
the two papers in no saved index record; the routes of section 7; and the figure readings, which are judgements.

Check of 28 November 2026, on Fable, of the Fable pass of 27 November 2026 in
`data/raw/public_pages/fable_passes_2026-11-27/item37c/`. The pass's files were not edited. This check's files are
in `data/raw/public_pages/fable_passes_2026-11-27/item37c/check_2026-11-28/`: `check.md` (this file), `values.checked.csv` (the pass's 55 rows with a verdict and
a named change each, and 11 added rows), `bib_entries.bib` (26 entries), `progress.md`, `report.md`, `pages/` (saved
copies with address, time and SHA-256), `text/`, `figures/`, `scripts/`, `derivations/`.

No graph measurement was taken or cited. Every number here is a literature value or a derivation from one.

## 1. Summary of the verdicts

- **55 rows: 37 hold, 16 corrected, 2 unverifiable, none fails.** Every quotation the pass gives is in the source it
  names (44 rows matched in the pass's saved pages; the abstract-only rows were re-read in PubMed and found again in
  Europe PMC's abstracts; one quotation, row 35, was in the publisher's typography and not PubMed's, and is
  re-transcribed). Every derivation was redone with a separate implementation and reproduces to the last digit shown,
  with one small inconsistency (TRPM2: 1.78 %, not 1.80 %).
- **Peer review.** All 28 papers behind the rows are articles in peer-reviewed journals (J Physiol, Biophys J,
  Neuron, J Neurosci, J Biol Chem, J Gen Physiol, PNAS, Cell Calcium, Cell, Pflugers Arch, Am J Physiol); PubMed and
  Europe PMC both type each as "Journal Article". No preprint is used, so the 18-month rule excludes nothing.
- **Three things the pass got wrong or missed, in order of weight.**
  1. **TRPC3/6 and TRPM6/7 having no solution on their sodium-present rows is not a new finding.** The rulings draft
     already records it with the owner's ruling (docs/item37_rulings_draft_2026-11-13.md, lines 371-375: "By the
     ranking's first criterion they fall through to their sodium-free measurements, flagged. The owner: "yes, with
     stated fallback""). The pass reported it as "reported, not ruled on" and, for TRPM6/7, gave no value, although
     the ruled fallback is derivable from the same paper (section 3.2).
  2. **TRPC6's twofold disagreement between its sodium-free rows is an artefact** of setting the NMDG permeability
     to zero and using the representative cell. With the paper's own NMDG permeability and its mean reversal
     potentials the three calcium concentrations agree at about 4 to 5 % (section 3.1). (Corrected on commit: the
     check put "twofold disagreement" in quotation marks as the pass's phrase; the pass wrote "TRPC6's sodium-free
     rows disagree twofold".)
  3. **The 3.2 % for 5-HT3A that the owner ruled is in the paper**, verbatim; the pass could not read the full text
     and left it unverified. It is read now (section 4).
- **Second sources.** The pass left seven populations single-sourced. This check found and read second measurements
  for alpha-7 (one agreeing, and one native central measurement pointing to about half), four P2X subtypes (one
  disagreeing: P2X3), HCN, GluN2A (a fourth, higher value), native heteromeric nicotinic receptors, and a source for
  TRPM3 (two splice variants of opposite calcium permeability; no number). Still single-sourced or missing are listed
  in section 5.

## 2. Verdict for each row of values.csv

Row numbers are the data rows of the pass's `values.csv` in order. "Reproduced" means recomputed by
`scripts/recheck_ghk.py`, which does not import the pass's code and finds the zero by bisection on the total current.

| Row | Entity | Pass's value | Verdict | Evidence and change |
|---|---|---|---|---|
| 1 | nicotinic heteromer, alpha4beta2 | 3.1 +/- 0.6 (n 5) | **holds** | quotation in pages/6889372d6c468f65.html (Results). Change: method: bath calcium added (was not extracted) |
| 2 | nicotinic heteromer, alpha4beta2 | 2.6 | **holds** | PubMed and Europe PMC abstract. Change: none; quotation confirmed in the PubMed record and in Europe PMC, 28 Nov 2026 |
| 3 | nicotinic heteromer, alpha3beta4 | 2.7 | **holds** | PubMed and Europe PMC abstract. Change: none; quotation confirmed in the PubMed record and in Europe PMC, 28 Nov 2026 |
| 4 | nicotinic heteromer, alpha4beta2 / alpha3beta4 / alpha4beta4 (chick) | 2.9 / 4.6 / 3.0 | **holds** | pages/94179acceb63227f.html (abstract, point 3). Change: none |
| 5 | nicotinic, native neuronal (sympathetic neurons) | 4.7 | **corrected** | PMC scan page abstract and PubMed. Change: second_source and note: a second native value exists (Fucile, Sucapane and Eusebi 2005, adult rat DRG, 2.2 +/- 0.6 %), so this is no longer the only native neuron value |
| 6 | nicotinic alpha7 homomer | 11.4 +/- 1.3 | **corrected** | PubMed and Europe PMC abstract (not in a saved page of the pass; its abstracts file holds a shortened wording). Change: second_source, agreement, note: second sources found and read (one agrees, one native central measurement points lower) |
| 7 | nicotinic alpha7 homomer | 8.8 +/- 1.5 | **holds** | PubMed and Europe PMC abstract. Change: second_source: native rat value added |
| 8 | NMDA, GluN1/GluN2A | 11 | **corrected** | PMC scan page abstract and PubMed. Change: second_source and agreement: a fourth recombinant value added (Schneggenburger 1996, 18.5 %) |
| 9 | NMDA, GluN1/GluN2A | 13.5 +/- 0.3 (n 13) | **holds** | pages/647119bacd9de914.html, Results and Table 1 (13.5 +/- 0.3, n 13). Change: species confirmed from the Methods ("wild-type rat NMDAR") |
| 10 | NMDA, GluN1/GluN2A | 14.1 +/- 0.9 (n 15) | **holds** | pages/6889372d6c468f65.html. Change: method: holding potential and bath calcium added |
| 11 | NMDA, GluN1/GluN2C | 8.2 | **holds** | PMC scan page abstract and PubMed. Change: none |
| 12 | NMDA, native hippocampal neurons (CA1 pyramidal, slice) | 10.69 +/- 2.13 (soma); 10.70 +/- 1.96 (dendrite), mean +/- SD | **holds** | PMC scan page abstract and PubMed. Change: none |
| 13 | NMDA, native hippocampal neurons (culture) | 12.4 | **holds** | PMC scan page abstract and PubMed. Change: none |
| 14 | NMDA, native forebrain (medial septal) neurons | 6.8 | **holds** | PubMed and Europe PMC abstract. Change: none; quotation confirmed in the PubMed record and in Europe PMC |
| 15 | AMPA, GluA2-lacking (unedited Q-form homomers) | 3.2 to 3.9 | **holds** | PMC scan page abstract and PubMed. Change: none |
| 16 | AMPA, GluA2-lacking (GluR-A(Q)) | 3.6 +/- 0.1 (n 9) | **holds** | Table 1: 3.6 +/- 0.1, n 9. Change: species confirmed rat |
| 17 | AMPA, GluA2-containing (edited R-form co-expressed) | 0.54 | **holds** | PMC scan page abstract and PubMed. Change: none |
| 18 | AMPA, native CA1 pyramidal (GluA2-containing) | 0.58 +/- 0.34 (soma); 0.66 +/- 0.25 (dendrite), mean +/- SD | **holds** | PMC scan page abstract and PubMed. Change: none |
| 19 | kainate, GluK2 unedited (Q) | 1.55 to 2.0 | **holds** | PubMed abstract. Change: none |
| 20 | kainate, GluK2 unedited (Q) | 2.4 +/- 0.1 (n 8) | **holds** | Table 1: 2.4 +/- 0.1, n 8. Change: species confirmed rat |
| 21 | kainate, GluK2 edited (R) | < 0.2 (R-form); 0.58 (Q and R co-expressed) | **holds** | PubMed abstract. Change: none |
| 22 | 5-HT3A homomer | 4.1 +/- 0.2 (no pipette ATP) | **corrected** | abstract; full text now read. Change: held, method and note: the full text was read on 28 Nov 2026 and the 3.2 % with ATP is verified (see the added row) |
| 23 | 5-HT3A homomer | 4.7 +/- 0.3 (n 8) | **holds** | pages/6889372d6c468f65.html. Change: none |
| 24 | 5-HT3AB heteromer | 2.0 +/- 0.3 | **holds** | abstract; full text now read. Change: held: full text now read; n added |
| 25 | P2X1 homomer | 12.4 +/- 1.6 (n = 5) | **corrected** | pages/6889372d6c468f65.html. Change: second_source and agreement: a second measurement found |
| 26 | P2X2 homomer | 5.7 +/- 0.3 (n = 18) | **corrected** | same. Change: second_source and agreement: a second measurement found |
| 27 | P2X3 homomer | 2.7 +/- 0.9 (n = 5) | **corrected** | same. Change: second_source and agreement: a second measurement found and it DISAGREES |
| 28 | P2X4 homomer | 11.0 +/- 0.7 (n = 14) | **corrected** | same. Change: second_source: a human value found |
| 29 | P2X5 homomer | 4.5 +/- 0.5 (n = 5) | **holds** | same. Change: none; still single-sourced (Samways and Egan 2007 used human P2X5 but its Table I gives no wild-type P2X5 Pf) |
| 30 | P2X7 homomer | 4.6 +/- 0.5 (n = 12) | **holds** | same. Change: none; still single-sourced |
| 31 | P2X, native (sympathetic neurons) | 6.5 | **holds** | PMC scan page abstract and PubMed. Change: none |
| 32 | HCN (HCN4 measured; HCN1-4 inferred by authors) | 0.60 +/- 0.02 | **corrected** | pages/92f1504ba7e0e9ef.html (abstract). Change: species and temperature extracted from the saved full text; a second measurement found |
| 33 | TRPV1 | 4.30 +/- 0.17 (n 16) | **holds** | PMC scan page abstract and PubMed. Change: note: the abstract's second native value added |
| 34 | TRPV1 | 9.9 +/- 0.4 (n 17) | **holds** | pages/f0b44f42de943ae9.html (Results). Change: none (the source prints "Pf%of" without a space) |
| 35 | TRPA1 | about 17 (basal); higher after mustard oil | **corrected** | PubMed and Europe PMC abstract. Change: quotation re-transcribed from the PubMed record (the pass's wording is not PubMed's); preparation and species filled from the record's MeSH terms |
| 36 | ASIC1a | not measurable (no fura-2 change at near-physiological Ca) | **holds** | PubMed and Europe PMC abstract. Change: preparation: a discrepancy inside the PubMed record noted |
| 37 | NALCN | 0 (ruled by the owner) | **holds** | rulings draft line 135. Change: none; the quotation is on line 135 of the rulings draft as cited |
| 38 | TRPC1/4 heteromer | 8.28 | **holds** | reproduced: 8.28 %. Change: derivation reproduced exactly; sensitivity to the figure reading added |
| 39 | TRPC1/5 heteromer | 2.76 | **holds** | reproduced: 2.76 %. Change: derivation reproduced exactly; sensitivity to the figure reading added |
| 40 | TRPC3/6 (TRPC6 measured) | no value from the sodium-containing recording (no positive zero); 1... | **corrected** | reproduced: 10.70, 5.01, 5.53 %. Change: the three sodium-free candidates are reproduced, but they are not the values to carry: with the mean reversal potentials of Fig. 6 and the NMDG permeability the paper's own 0.02 mM Ca row implies, the rows agree at about 4-5 % |
| 41 | TRPM2 | 1.80 | **corrected** | reproduced as computed (1.80), but see change. Change: value 1.80 -> 1.78: the pass back-calculated the reversal potential with [Na]i 147 and solved the zero with [Na]i 149; with one value used both ways the result is 1.78 |
| 42 | TRPM6/7 (TRPM7 measured) | NO VALUE: no positive zero exists | **corrected** | reproduced: no positive zero in all four cases. Change: the "no value" holds for the sodium-containing row only; the owner already ruled the sodium-free fallback for TRPM6/7 (rulings draft lines 371-375), which the pass did not derive. Candidate from the same paper's isotonic calcium solution added |
| 43 | TRPV3 | OWED: not derived | **unverifiable** | not read by the pass or by this check. Change: none; still owed. Europe PMC holds no copy (checked 28 Nov 2026), jbc.org is closed by robots |
| 44 | TRPM3 | MISSING | **corrected** | -. Change: a source exists (abstract): TRPM3 has two pore splice variants of opposite divalent permeability; still no Pf |
| 45 | TRPM4/5 | not sourced as a number | **holds** | docs/membrane_potential_constants.md line 523; PubMed abstract. Change: none; quotation confirmed verbatim in the PubMed record on 28 Nov 2026 (bib key launay2002trpm4) |
| 46 | TRPC1/4 heteromer | 4.03 (activities); 1.68 (concentrations); authors' own about 2.7 (m... | **holds** | reproduced: 4.027 / 1.678. Change: derivation reproduced exactly (4.027 / 1.678) |
| 47 | TRPC1/5 heteromer | 1.26 (activities); 0.527 (concentrations); authors' own about 0.75 ... | **holds** | reproduced: 1.264 / 0.527. Change: derivation reproduced exactly (1.264 / 0.527) |
| 48 | TRPC3/6 (TRPC6), sodium-containing | NO POSITIVE ZERO: -28.4 (activities), -11.9 (concentrations) | **holds** | reproduced: -28.44 / -11.85; quotations in pages/8602a45d302ce6b7.html. Change: derivation reproduced exactly; note that this is already in the rulings draft with the owner's ruling |
| 49 | TRPC3/6 (TRPC6), sodium-free | 5.34 at 2 mM Ca (-56 mV); 2.35 at 20 mM Ca (-24 mV); 2.61 at 2 mM w... | **corrected** | reproduced: 5.344, 2.352, 2.611. Change: values reproduced; the row to carry uses the Fig. 6 means and P_NMDG 0.05 |
| 50 | TRPM2 | 0.817 (activities); 0.341 (concentrations); authors about 0.9 (thei... | **corrected** | reproduced as computed (0.817), but see change. Change: 0.817 -> 0.806 and 0.341 -> 0.336 (one [Na]i used both ways) |
| 51 | TRPM6/7 (TRPM7) | NO POSITIVE ZERO: -39.4 to -0.76 (activities) over the two candidat... | **holds** | reproduced: -39.38 to -0.762. Change: derivation reproduced exactly; already in the rulings draft with the owner's ruling |
| 52 | TRPV3 | OWED | **unverifiable** | -. Change: none; owed |
| 53 | TRPV1 (sodium-free biionic) | 8.08 (activities); 3.37 (concentrations); 9.71 (authors' gammas); a... | **holds** | reproduced: 8.079 / 3.366 / 9.71; 15.90 %; 0.581. Change: derivation reproduced exactly (8.079 / 3.366 / 9.71; 15.90 %; odds ratio 0.581; inverse 4.7) |
| 54 | TRPV1 (sodium-containing) | 8.31 (activities); 3.46 (concentrations). Predicted Pf 16.27 % agai... | **holds** | reproduced: 8.306 / 3.461; 16.27 %. Change: derivation reproduced exactly (8.306 / 3.461; 16.27 %) |
| 55 | other channels (NMDA, AMPA, kainate, nicotinic, 5-HT3, P2X, TRPA1, HCN) | REMAINING: not re-derived | **holds** | -. Change: still remaining; one lead added |

Rows added by this check (56 to 66 of `values.checked.csv`): 5-HT3A with ATP 3.2 +/- 0.3 %; native alpha-7 9.5 +/-
1.5 %; native central alpha-7 as a ratio to NMDA (0.46); native heteromeric nicotinic 2.2 +/- 0.6 %; GluN1/GluN2A
18.5 +/- 1.3 %; HCN2 and native I(f) about 0.5 %; P2X1 12.1, P2X2 (tagged) 6.7, P2X3 4.8, human P2X4 16.0 %; native
proton-gated TRPV1-like current 1.65 +/- 0.11 %.

## 3. Corrections

### 3.1 TRPC3/6 (rows 40 and 49): use the means and the paper's NMDG permeability

- The pass used the representative cell of the text ("In NMDG-containing solution with 2 mm Ca2+, the reversal
  potential was -56 mV ... with 20 mm Ca2+, the reversal potential was shifted to -24 mV", Estacion et al. 2006,
  Results, full text) and P_NMDG = 0, and got Pf at the build's conditions of 10.70 % and 5.01 %, a twofold
  disagreement (the pass: "TRPC6's sodium-free rows disagree twofold"; corrected on commit, the check had put
  "twofold disagreement" in quotation marks as the pass's phrase).
- The paper's means are in its Fig. 6 ("The mean(+/- s.e.m.) reversal potentials for several experiments are plotted
  in Fig. 6"; legend: "n = 3-17 for each data point"). My reading of the figure (saved as
  `figures/estacion2006_fig6.jpg`; reading error about 2 mV), NMDG with 0 K+: 0.02 mM Ca about -71 mV, 2 mM about
  -57.6 mV, 10 mM about -38.5 mV, 20 mM about -22 mV. So the rulings draft's "-58 mV" is the mean and is right. The
  pass did not say that the draft should read -56: it wrote "The rulings draft quotes -58 mV; the paper's text gives
  -56 mV for the representative cell (means are in Fig. 6 only)", which this reading agrees with (corrected on
  commit: the check had read the pass as remarking that the draft should read -56).
- In 0.02 mM Ca the current still reverses near -71 mV (mean) or -82 mV (the text's cell), which a channel
  impermeable to NMDG would not do. The biionic zero gives P_NMDG/P_Cs of at most 0.054 (mean) or 0.035 (cell). The
  authors say the same and set 5 %: "the small inward current seen under this condition reflects, at least in part,
  a slight permeability of TRPC6 current for NMDG" (Results); "the contribution of leak current and the
  permeability of TRPC6 channels for NMDG in the simulations was set at 5% of the Na+ permeability" (the passage
  describing the pore model).
- Redone with P_NMDG/P_Cs = 0.05 and the means (`scripts/trpc6_nmdg.py`, `derivations/trpc6_nmdg_output.txt`;
  activities 0.72 and 0.30, 295.15 K, exact zero):

  | Bath Ca | Mean reversal (figure reading) | P_Ca/P_Cs, activities | Pf at the build's conditions |
  |---|---|---|---|
  | 2 mM | -57.6 mV | 2.32 | 4.95 % |
  | 10 mM | -38.5 mV | 1.79 | 3.86 % |
  | 20 mM | -22 mV | 2.32 | 4.94 % |

  The three rows agree, and agree with the authors' pore-model estimate ("contributes only a small percentage (~4%)
  to whole-cell currents in the presence of extracellular Na+", abstract). With P_NMDG = 0 the same means give 10.06,
  4.98 and 5.51 %: only the 2 mM row moves, because at 2 mM Ca the NMDG current is about half of the inward current.
- **For the owner:** whether a measured P_NMDG belongs in the registered form. It is a constant-field permeability
  taken from the same paper, not a surface-charge term or a further model, but the form as ruled does not name it.
  If it is admitted, TRPC3/6's sodium-free fallback is about 4.5 % (3.9 to 5.0); if not, the rows are 10.1, 5.0 and
  5.5 % and still disagree. Either way these are figure readings and order-of-magnitude values.

### 3.2 TRPM6/7 (rows 42 and 51): the ruled fallback was not derived

- The sodium-present row has no positive zero; reproduced. That is already ruled (rulings draft lines 371-375), and
  the ruled course is the sodium-free measurement, flagged. The draft's zero-calcium reversals are "+8.8 and -0.9
  mV"; the pass and this check get +3.1 mV (TRPC6: 164 mM monovalent outside against 145 mM caesium inside) and -0.03
  or -5.96 mV (TRPM7, internal caesium 145 or 185 mM). The earlier pass's inputs are not on disk, so the difference
  cannot be traced; the conclusion is the same.
- The same paper holds a sodium-free measurement. "Isotonic solutions were prepared from Cl- salts of the relevant
  metal ions in distilled water at concentrations of 120 mM (osmolarities, 295-310 mOsm; pH, 5.1-5.5)" (Methods);
  Fig. 4C gives the "Relative shift of reversal potential (Erev) to control Erev ... induced by application of the
  respective isotonic divalent solutions ... The average control reversal potential before application was -7.5 mV
  +/- 5 mV (n = 31)" (legend). My reading of the calcium bar is about +29 mV (s.e.m. about 3; saved as
  `figures/monteilh2003_fig4.jpg`), so the reversal in 120 mM CaCl2 is about +21.5 mV.
- Exact zero at +21.5 mV, 296.15 K, caesium 145 to 185 mM and sodium 8 mM inside (`scripts/trpm7_isotonic.py`):
  P_Ca/P_Na 5.9 to 7.4 on activities (2.5 to 3.1 on concentrations), **Pf at the build's conditions 11.7 to 14.3 %**;
  over the control's +/- 5 mV, 8.7 to 19.0 %.
- Flags that go with it: a figure reading by this check; the recording is not leak-corrected ("data were analyzed
  without correcting for leak currents"); the solution is unbuffered at pH 5.1 to 5.5; the internal caesium is not
  fully specified ("HEPES·CsOH" has no concentration, corrected on commit from "HEPES.CsOH": the source prints a
  middle dot; Cs-BAPTA 10 mM adds up to 40 mM); magnesium is permeant and 1 mM
  is inside; and the authors write that "correct permeability ratios based on GHK-based calculations do not
  adequately describe this channel's permeability" (Discussion). It is a candidate for the flagged fallback, not a
  verified value: a further pass should re-read the figure and look for a second TRPM7 measurement.

### 3.3 TRPM2 (rows 41 and 50): 1.78 %, not 1.80 %

The pass inverted the authors' "~0.9" to a reversal potential using [Na]i = 147 mM (their NaCl) and then solved the
zero with [Na]i = 149 mM (NaCl plus Na2ATP). With either value used both ways the result is P_Ca/P_Na 0.806 on
activities (0.336 on concentrations) and Pf 1.78 %. For the authors' ratio between 0.85 and 0.95 the Pf is 1.68 to
1.87 %. The 1 mM MgCl2 inside is ignored. The value stays a back-calculation from a rounded ratio, as the pass says.

### 3.4 5-HT3A (rows 22 and 24): the ruled 3.2 % is verified

Noam, Wadman and van Hooft 2008, full text (PMC2538825, read 28 November 2026), Results: "When we included either
ATP or Pi (5 mm) in the pipette solution, a significant reduction of 20-35% in Pf% was observed for the homomeric
5-HT3A receptor, with Pf% values of 3.2 +/- 0.3% in the presence of ATP (n = 9; Fig. 5C) and 2.7 +/- 0.3% in the
presence of Pi (n = 9; not shown)." Without ATP: "The Pf% value of h5-HT3A at -73 mV amounted to 4.1 +/- 0.2% (n =
17, Fig. 5B)"; heteromer "2.0 +/- 0.3% (n = 9, Fig. 5B)". Human receptors, HEK293, -73 mV, 2 mM Ca. The with-ATP
value has no second source; the without-ATP value agrees with Egan and Khakh's 4.7 +/- 0.3 % (rat).

### 3.5 Second sources found (rows 5 to 8, 25 to 28, 32, 44)

- **Alpha-7.** Fucile, Sucapane and Eusebi 2005 (full text): native alpha-7* receptors of neonatal rat DRG neurones,
  "we obtained a Pf of 9.5 +/- 1.5%, similar to the value measured for the rat alpha7-nAChRs in a heterologous
  expression system" (Results; n = 4, -70 mV, 2 mM Ca). Same laboratory as the 11.4 % and 8.8 %. **Against it for
  central neurones:** Fayuk and Yakel 2005 (full text), native alpha-7 receptors of rat hippocampal CA1 interneurones
  in the slice: "we estimate that the Ca2+ permeability of the alpha7-containing nAChRs in rat hippocampal
  interneurones is about 46% of that of NMDA receptors in the same cells" (Results). That is a ratio of calcium rise
  to charge, not a Pf; against a native hippocampal NMDA Pf of 10.7 to 12.4 % it corresponds to roughly 5 to 6 %,
  half the recombinant human 11.4 %. By the ranking (native neurones first) this is the measurement nearest the
  population, and it disagrees with the value the pass leads with. Recorded, not settled.
- **Native heteromeric nicotinic.** Fucile 2005: adult rat DRG, "a Pf value of 2.2 +/- 0.6%", against Rogers and
  Dani's 4.7 % in sympathetic neurones. Two native values that disagree, both peripheral.
- **GluN1/GluN2A.** Schneggenburger 1996 (abstract): "18.5 +/- 1.3% at 2 mM [Ca]\(o) and -50 mV", "higher than the
  ones reported previously". The recombinant spread is now 11 / 13.5 / 14.1 / 18.5 %.
- **P2X.** Samways and Egan 2007 (full text, Table I; same laboratory as Egan and Khakh 2004, a separate study, which
  the table note places elsewhere: "we did not pool these two datasets because they were obtained in separate
  studies performed at distinct locations (Cambridge, UK versus St. Louis, MO)"; corrected on commit):
  rat P2X1 12.1 +/- 0.8 % (agrees with 12.4); tagged rat P2X2 6.7 +/- 0.2 % beside the untagged 5.7, which Table I
  marks "Not different from the WT P2X2 receptor" (footnote d; corrected on commit: the check set 6.7 "against"
  5.7, leaving this out); **rat P2X3 4.8 +/- 0.3 %
  against 2.7 +/- 0.9 %, a disagreement**; human P2X4 16.0 +/- 1.0 % against rat 11.0 %. The ranking prefers human,
  so 16.0 % is the P2X4 candidate. P2X5 and P2X7 stay single-sourced.
- **HCN.** Yu et al. 2007 (abstract; same laboratory): "Ca(2+) flux contributed to approximately 0.5% of current
  produced by the HCN2 channel or I(f)". Two isoforms and a native current now agree at 0.5 to 0.6 %.
- **TRPM3.** Oberwinkler et al. 2005 (abstract): "Whereas TRPM3alpha1-encoded channels are poorly permeable for
  divalent cations, TRPM3alpha2-encoded channels are well permeated by Ca(2+) and Mg(2+)." No Pf; the population
  needs a choice of splice variant first.

### 3.6 Smaller corrections

- Row 35 (TRPA1): the quotation is re-transcribed from PubMed ("approximately 17%", "-80 mV", "3 A"); the cell type
  and species the pass called "not in abstract" are in the record's MeSH terms (CHO cells, mouse).
- Row 36 (ASIC1a): the abstract says "human embryonic kidney cells" and the record's MeSH terms list COS cells; the
  full text would settle it.
- Rows 9, 16, 20: species confirmed as rat from Jatzke's Methods. Row 32: human HCN4, 22 to 24 C, both in the saved
  full text. Rows 1 and 10: bath calcium 2 mM.
- Row 33: the same abstract gives a second native value, the slowly inactivating proton-gated current, 1.65 +/- 0.11
  % (n = 17).
- Rows 38 and 39 (TRPC1/4, TRPC1/5): the figure readings were re-read on the pass's saved image (about -28 and -53.5
  mV; panel I about 2.7 and 0.8) and agree with the pass; a 2 mV reading error moves the Pf between 7.6 and 9.1 %
  and between 2.5 and 3.0 %.
- Row 53: Samways and Egan 2011 state no liquid-junction correction, and say their measured Pf "did not
  substantially deviate from values estimated using the GHK model as [Ca2+]o was increased from 0.3 to 10 mM (Fig.
  4b)". The pass's own prediction for TRPV1 (15.9 % against the 9.9 % of the 2008 paper) does not fit that sentence;
  the 2011 paper's wild-type Pf at 2 mM is in its Fig. 4 only and was not read.
- The pass's report, section 4, "A property worth recording" (Pf at the build's conditions is the same on activities
  and on concentrations when one convention is used throughout): confirmed in every row recomputed here. It follows
  from one coefficient per valence; it would fail with coefficients that depend on ionic strength.

## 4. Is each value what the sub-item asks for?

37c (a) asks for each population's "own measured Pf, from two sources where possible, with any gap stated"; the
ranking asks, in order, for a re-derivable measurement, matching subunits, a sodium-containing solution, native
neurones before cell lines, human, and temperature nearest 37 C.

- **Measure and units.** Every measured row is a fractional calcium current in per cent by dye flux, which is what
  [P 3] asks for, except the Fayuk and Yakel ratio (added row) and TRPC6's "~4%" (a pore model). Derived rows are
  flagged as such.
- **Conditions differ from the build's and no row is converted.** The measured values were taken at -50 to -120 mV,
  1.6 to 2.5 mM Ca and 20 to 25 C; the build's conditions are -72.6 mV, 2 mM Ca, 310.15 K. HCN's 0.60 % is at -120
  mV. The sub-item does not say whether a measured Pf is carried as measured or moved to the build's conditions;
  the pass carries them as measured without saying so. For the owner.
- **Native against recombinant.** Native measurements exist for NMDA (mixed GluN2), GluA2-containing AMPA,
  nicotinic heteromers (two, disagreeing), alpha-7 (DRG; hippocampal as a ratio), P2X (unassigned subtype), TRPV1
  (DRG) and ASIC. All but the hippocampal and septal ones are peripheral neurones. Everything else is recombinant in
  HEK293, BOSC 23, GH4C1 or CHO cells.
- **Species.** Human: alpha4beta2, alpha3beta4, alpha-7, 5-HT3A and 5-HT3AB, HCN4, TRPC6, TRPM2, P2X4 (added).
  Rat or mouse or chick: the rest.
- **TRPV1.** The native value (4.30 %, rat DRG) is first by the rule, and the recombinant 9.9 % is the one the
  calibration row uses. Both are capsaicin; the proton-gated values (1.65 native; 3.5 and 6.6 recombinant) make a
  second activation state, so the geometric-mean rule may apply to TRPV1 as it does to TRPV3. Not ruled.
- **Calibration rows.** [P 4] asks for "the re-derivation of the calibration rows". The pass re-derived TRPV1 only
  (two rows, both reproduced). The list of the 17 rows, 10 of them clean, is in pass reports that are not on disk.

## 5. What the sub-item needs that is still not found

| Need | State after this check |
|---|---|
| TRPV3 (Chung et al. 2005, Table I and solutions) | Unread. jbc.org closed by robots (27 November); Europe PMC holds no copy (28 November). Needs the owner's copy. |
| TRPA1 stimulated Pf and reversal potentials (Karashima et al. 2010) | Unread. Human check at pmc.ncbi.nlm.nih.gov on 27 and 28 November; europepmc.org's PDF closed by robots; Europe PMC REST answered 500 four times. Needs the owner's copy. |
| ASIC1a upper bound (Samways et al. 2009) | Same refusals. Abstract only: no measurable calcium. |
| GluN2B and GluN2D Pf | None found. Schneggenburger 1996 and 1998 are GluN2A only. `traynelis2010glutamate` Table 18 (GluN2B 15.9 %) is still unchecked against the typeset table. |
| GluK2(R), 5-HT3AB, P2X5, P2X7, GluN2C | Single-sourced. Second sources tried: Jatzke 2002 (Q forms only), Samways and Egan 2007 (no wild-type P2X5 or P2X7 Pf in Table I), PubMed searches of 28 November. |
| TRPM3 | Qualitative only (two splice variants); no Pf and no reversal potential read. |
| TRPM4/5 | "without significant permeation of Ca2+" (Launay et al. 2002, abstract); no number. |
| TRPC1/4, TRPC1/5, TRPM2 | Derived from one paper each, sodium-free, figure readings or a rounded ratio. No second source. |
| The calibration row list | Not on disk; the session has to pass it on from its transcripts. |
| The source of the activity constants 0.30 and 0.72 | Named in the rulings draft (line 95-96, "Guggenheim, with MacInnes as a sensitivity check"); the sourcing pass is not on disk. Not re-sourced here. |
| The population list `[P 1]` of 37a | Not filled, so which of these entities are populations is still open. |

## 6. For the owner

1. **Alpha-7:** recombinant human 11.4 %, native rat DRG 9.5 %, or the native hippocampal ratio (about 46 % of NMDA,
   near 5 to 6 %)? The last is the only central-neurone measurement and is not a Pf.
2. **TRPC3/6 fallback:** admit the paper's NMDG permeability (about 4.5 %, the rows agreeing) or keep P_NMDG = 0
   (10.1, 5.0, 5.5 %, disagreeing)?
3. **TRPM6/7 fallback:** accept the isotonic-calcium candidate (about 12 to 14 %, range 9 to 19 %) with its flags, or
   send it to a further pass for a second measurement?
4. **P2X3:** 2.7 or 4.8 %, one laboratory, two studies. **P2X4:** rat 11.0 or human 16.0 %.
5. **Measured Pf at the paper's conditions or at the build's?** (section 4).
6. **TRPV1:** does the proton-gated state bring it under the geometric-mean rule?
7. **Papers needed from the owner's library:** Chung et al. 2005 (doi 10.1074/jbc.M500596200), Karashima et al. 2010
   (doi 10.1016/j.bpj.2009.11.007), Samways et al. 2009 (doi 10.1016/j.ceca.2008.12.002); also useful: Oberwinkler et
   al. 2005 (doi 10.1074/jbc.M503092200), Schneggenburger 1996 (doi 10.1016/S0006-3495(96)79782-5), Yu et al. 2007
   (doi 10.1152/ajpcell.00598.2005), and the scans of Burnashev 1995, Garaschuk 1996, Zeilhofer 1997 and Rogers and
   Dani 1995 for their solutions and temperatures.

## 7. Routes that failed in this check

- `pmc.ncbi.nlm.nih.gov` answered a check that the visitor is human for PMC2830466, PMC2890224, PMC1849975 and
  PMC1225191 (28 November 2026). Respected. It served PMC2538825, PMC1464485, PMC1464780 and PMC2151611.
- `europepmc.org/articles/<PMCID>?pdf=render` for PMC2830466 and PMC2890224: disallowed by that site's robots file.
  Respected.
- Europe PMC REST `fullTextXML` for PMC2538825, PMC2830466 and PMC2890224: HTTP 500 (five requests). Its search
  service answered normally.
- The PubMed connector's full-text tool for PMC2538825: "PMC sent no full text".
- No page or tool result carried text addressed to an AI assistant, apart from the PubMed connector's standing
  notice asking that PubMed be named and DOIs given, which is the tool's own terms and is followed in the
  bibliography entries.
