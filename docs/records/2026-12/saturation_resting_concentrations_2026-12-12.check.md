# Substance check of `saturation_resting_concentrations_2026-12-12.md` (pass SAT-B, resting concentrations S0)

12 December 2026. Run on Fable 5.2 (`claude-fable-5-2`), as the substance part of a check round: does each source
support what it is cited for, read in context; are measured, inferred and open things kept apart; which sources
should have been tried; do the proposals follow CLAUDE.md's modelling and source rules. The mechanical part (works
exist, quotations word for word, references resolve) is the Opus check beside this file
(`saturation_resting_concentrations_2026-12-12.mech.md`, N1 to N11) and is not repeated. This check edited nothing
but this file and its log (`saturation_resting_concentrations_2026-12-12.check.progress.md`); nothing was committed.

**No graph was measured**, by the record or by this check. Human-GEM ids are v2.1.1's, as the record says.

Sources re-read here: the saved copies of Zhu et al. 2021, van de Bank et al. 2015, Ding et al. 2016, Ronowska et al.
2018 (Tables 1 and 2), Koschinski and Zaccolo 2017 (abstract), and the abstracts of Lerma 1986, Parsons and Justice
1992, Ballarin 1991, Burger 1989, Iotti 1996 and Pouwels and Frahm 1998, all in the pass's `SAT-B_pages/`; Ren, Sherry
and Malloy 2015 in full through the PubMed connector (PMC4772768, doi 10.1002/nbm.3384); row 9.167 of
`docs/open_decisions.md`. One source new to the record was read: Granerud et al. 2025, a scoping review of
microdialysis values in healthy brain tissue (PMID 40055196, PMC11889025; saved
`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1212/SAT-B_check_pages/bd9b2b4e6da3c837.txt`,
with its sidecar; its licence infon reads CC BY-NC-ND 4.0, recorded in passing and not verified).

## 1. Summary

The numbers the record takes are in the sources it names, and its arithmetic holds (one rounding slip, N12). The
record keeps measured, inferred and open apart in most places and is candid about how far it got. Four conclusions do
not stand as written, and each has a short fix.

**Blocking (4).**

- **B1. Section 5 reads a ratio of amounts as a difference in concentration ("by 2.8-fold for Pi").** Ren et al. 2015
  obtain the two Pi values by scaling each peak's area to gamma-ATP taken as 3 mM ("converted to 31P metabolite
  concentration ... in reference to γ-ATP as an internal standard"), from a non-localised acquisition, and describe
  them as "two distinct pools of Pi with an intensity ratio of ~ 1 : 3". So 0.85 and 0.30 are pool sizes per
  ATP-containing tissue, not the concentration in cell water and in extracellular fluid. The table's note on the
  `MAM02751e` row says so ("per tissue volume, not per litre of extracellular fluid"); section 5 does not, and counts
  it as evidence that "one S0 per node cannot stand for both the `c` and the `e` copy". Divided by the volume each
  pool occupies the ratio shrinks and may reverse (the extracellular share of brain volume is not in any source read,
  so no corrected figure is given here). Fix: strike Pi from that sentence, and mark the `e` row's 0.30 mM as not
  usable as S0 for the `e` copy as it stands. The pH difference (6.99 against 7.38) is a chemical-shift measurement
  and stands.
- **B2. Option 1 (b) leaves ATP linear on a premise no source read supports, and the record's own source points the
  other way.** Section 6 says that for "ATP (Mg-bound)" the "total overstates the free pool by an amount no source
  read gives", and option 1 (b), which the pass leans to, therefore keeps ATP's edges linear. Ren et al. 2015 give the
  amount: their Eq. 11 is [MgATP] = [Mg2+] / (kd + [Mg2+]) x [ATP], with kd = 0.05 mM, and their Eq. 10 with the
  shifts printed in Table 1 gives free Mg2+ of about 0.41 mM (N1 below), so about 89% of ATP is MgATP by the paper's
  own equations. Whether the species an enzyme's Km refers to is MgATP or uncomplexed ATP is a property of each assay
  and was not read by the pass or by this check; the record assumes the uncomplexed one for every edge without a
  source. And "linear" is not a neutral holding value: under 9.167's map it is e = 1, the statement that S0 is far
  below K, which for a pool measured at 2.8 mM is the least supported choice on the page, and section 6 itself says
  the sourced S0 "matter most for the abundant pools (glutamate, glutamine, ATP, PCr, NAA at millimolar)". Fix: take
  ATP out of the "linear until a free value is sourced" group in option 1 (b), or state the choice as an open
  question with the MgATP share beside it. The same care is owed to the phrase for NAD+: the record's reason
  (protein-bound NADH) is given for NADH, and no source read says how much of NAD+ is bound.
- **B3. Adenosine: the source's own conclusion is a range, and the record carries its low end as the value.**
  Ballarin et al. 1991's abstract ends: "The present results indicate that the physiological adenosine level in
  striatal extracellular space is in the range 40-460 nM." The record (4.1) and the table give "adenosine 40 nM". An
  elevenfold range decides e on any edge whose K sits between the two ends. Fix: carry "40 to 460 nM (the authors'
  range; 40 nM is the in-vitro-calibrated resting estimate)" in both places.
- **B4. The human microdialysis glutamate row: the unit is now confirmed, and the row is wrong on n and incomplete on
  spread.** (i) Granerud et al. 2025, Table 3, lists Reinstrup (2000) under a column headed "Glutamate (µmol/L)":
  16 ± 16 awake at 0.3 µL/min (and 17 ± 12 anaesthetised, 7 ± 5 awake immediately after surgery, both at 1.0). So
  micromolar stands on a second source, a secondary one; 4.3 point 5 and step 13 (v) of the pass's log can close, with
  the article itself still the primary check. (ii) The same review: "Glutamate levels were measured in four
  patients"; the table row says "n = 9" for glutamate. (iii) The other human values for healthy tissue in that table
  are 20.22 ± 3.39 (Kanthan 1995, SEM), 1.66 ± 0.70 (Lindvall 2008) and lower than Reinstrup's again in Buchanan 2016,
  so "16 µM (human bedside dialysis)" is one of four values spanning about twelvefold, and the review concludes
  "This heterogeneity makes it difficult to compare the reported values." Option 2 (b) ("a dialysis value ... human
  available") should say that. Fix: correct n, add the review as the second source on the four Reinstrup rows, and
  give the human range in 4.3 point 1.

**Non-blocking (14)**, in section 2. The ones that bear on the owner's options are N1 (free Mg2+ can be derived from
Ren's text and table), N2 (the in-cell K of the record's own cAMP source), N3 (what "stays linear" asserts), N4 (the
repository address may not have been refused by the site) and N5 (the groups whose spread is quoted are the pass's
own).

## 2. Non-blocking findings

- **N1. Free Mg2+ is called "not sourced", but a value follows from Ren et al. 2015's text and Table 1.** Eq. 10:
  [Mg2+] = kd (δATP − δα−β) / (δα−β − δMgATP), kd = 0.05 mM, limits 10.82 and 8.32 ppm. Table 1: α-ATP −7.56 ± 0.02,
  β-ATP −16.15 ± 0.05 ppm, so δα−β = 8.59. Then 0.05 x 2.23 / 0.27 = **0.41 mM**, and 0.34 to 0.53 mM over the two
  shifts' SDs. This is this check's derivation from the paper's equation and printed shifts, not a number the paper
  prints (its own value is in Fig. 2b, unread), and it is sensitive to the calibration constants, which is what Iotti
  et al. 1996 is about. It belongs in the record as inferred, with the figure still owed.
- **N2. The record's cAMP source says, as its main result, that an in-vitro K misstates the K in a cell.** Koschinski
  and Zaccolo 2017: "the sensitivity of PKA to cAMP is almost twenty times lower when measured in cell than when
  measured in vitro". With the abstract's own numbers, an in-vitro Ka of 100 to 300 nM beside S0 of about 1 µM gives
  e of 0.09 to 0.23, and a K twenty times higher gives 0.67 to 0.86. The record cites the paper only for "about 1 µM,
  not brain". This is one pair and not brain, so it settles nothing, but it is direct evidence in the pass's own
  folder that e = K / (K + S0) can be wrong through K as much as through S0, and section 6 ("Which S0 belongs beside
  K") should name it for the pass that maps K.
- **N3. "Stays linear" is treated as the cautious default in options 1, 3 and 5; it is the assumption S0 ≪ K.** For
  the millimolar pools the record's own numbers make that assumption doubtful, and a marked tissue total may be
  nearer physiology than e = 1. CLAUDE.md's rule (the version closest to physiology, a numerical or convenience
  choice only with a stated justification) applies to both arms: a stand-in total needs its justification recorded,
  and so does a linear edge on a node known to be abundant. The options would read more fairly if each said which
  assumption its "linear" makes. Option 1's lean to (b) is a lean to a stand-in for coverage; the record says (a) is
  closest to physiology, and should add that choosing (b) carries a justification into `docs/open_decisions.md`.
- **N4. The address github.com/agudmundson/mrs-database may not have been refused by the site.** One request by this
  check through `experiments/read_public_page.py` (18:43 UTC) returned HTTP 403 with content type
  `application/json`, 736 bytes, and the reader's line "robots_file: none served". GitHub's site serves a robots
  file and HTML pages, so the answer may come from this session's network route. That was not established (the
  reader does not save a refused body; no further request was made). Section 8 should say "403, origin not
  established" and not rest "needs the owner to open its repository" on a site refusal; the article's own
  supplementary files (PMC10561665) are a route not yet tried.
- **N5. The spreads in section 6 are for groups the pass chose.** Row 9.167 says only "a value for a group". The
  record's groups are whole method families and "the extracellular transmitters read" (dopamine to glutamine,
  46,000-fold; glutamine is not a transmitter). Narrower groups in the same table are tight: glutamate, aspartate
  and GABA by one dialysis method lie within 0.8 to 2.9 µM (3.6-fold). So "A group value is not supported by the
  spread read" holds for the groups named, not for group values in general. The sentence "A group median would be
  wrong by more than e is sensitive to on most edges" has no K behind it (no K was read) and should go or be marked
  as the pass's expectation.
- **N6. "The sourced S0 matter most for the abundant pools" does not follow.** What matters is S0 against K. A
  nanomolar pool beside a nanomolar-affinity site is as sensitive as a millimolar pool beside a millimolar Km;
  extracellular dopamine (4.2 nM) and adenosine (40 to 460 nM) are the cases in the table. No K was read for either,
  so this is a caution on the wording, not a counter-finding.
- **N7. Acetyl-CoA: the review's "about 10 and 7 µmol/L" sits in a table whose rows spread far wider than the record
  reports.** Ronowska et al. 2018, Table 2, whole-tissue rows: rat whole brain 3.4 ± 1.3 and 4.0 ± 1.5, "60 days old"
  2.5, cerebrum 7.0, thalamus 11.8, and frontal cortex of two rat lines 128 ± 9 and 99 ± 5; mitochondrial rows 7.5 to
  28.5 (the Opus check's N7). The record's "region matters modestly ... 1.7-fold" uses the cerebrum-to-thalamus rows
  only; whether those share one reference could not be told from the saved copy, which drops the reference column.
  The worked e (0.85 and 0.32) is labelled an illustration and its arithmetic holds, but with S0 anywhere from 3.4 to
  17.6 µM the citrate synthase e runs 0.59 to 0.21. The table's `c` row also lists whole-tissue regional values and
  whole-cell values for the N9 and C6 lines beside the SN56 cytoplasm fraction (7.2) as one series; and its note "so
  e is near 1 on those edges" overstates the review's "from 2 to 20 times lower" than Km, which is e of 0.67 to 0.95.
- **N8. van de Bank et al. 2015: two caveats the authors state are not carried.** (i) Their inclusion rule (CRLB ≤
  50%) "could introduce a bias towards higher concentrations in metabolites with CRLBs in the threshold range"; GABA
  (33 of 54 spectra) and lactate (32 of 54) are the two rows this touches, so 1.3 and 0.8 mM may be high. (ii) For
  glutamine, glutathione and total NAA "absolute concentrations between institutes contain a bias" (glutamine: 66%
  and 63% of variance between institutes). The record's grey-to-white ratio of 2.2 for glutamine, used in 4.3 point 3
  as a hint about a glial pool, rests on the least reproducible of the well-fitted rows. The subjects were 33 ± 5
  years old against about 60 in Zhu et al. 2021; the free-creatine subtraction crosses that as well as region and
  method (the record marks it method-dependent).
- **N9. The receptor-current glutamate is a slice measurement; its in-vivo reading is the authors' suggestion.**
  Herman and Jahr 2007: "We suggest that ambient concentrations of glutamate in vivo are also in the nanomolar
  range". Chiu and Jahr 2017 is also a slice. The record files 25 nM under "Measured" (true for the slice) and option
  2 (a) calls it "the quantity a receptor or transporter edge sees" without that step. Each of the three families
  then has a named bias of opposite sign (a superfused slice; a probe in tissue), and option 2 should say so. Using
  the receptor value for glutamate while other transmitters take dialysis is within the uniform-method rule's
  microdialysis exception as the record argues, provided every cross-transmitter comparison is then marked
  method-dependent, which the option does not yet say.
- **N10. Family A is not one calibration as tabled.** Section 3 says a comparison within A is uniform "(one sequence,
  one calibration, one voxel)". The table takes ATP, PCr and NAD from Zhu et al. 2021 (ATP measured against a
  phantom, 2.82 mM) and Pi inside and outside from Ren et al. 2015 (scaled to ATP assumed at 3 mM). The difference
  is 6%; it should be stated, or Ren's values rescaled and marked.
- **N11. Three small misreadings.** (i) Table, `MAM02482e` note: "0.35 to 0.44 mM between wake and sleep or
  anaesthesia". In Ding et al. 2016 0.35 is the shift imposed by an artificial solution and 0.44 the
  awake-to-isoflurane shift; the natural sleep-to-wake shift in [Mg2+]e is 0.11 ± 0.01 mM (and 0.13 back). (ii)
  Lerma et al. 1986: the abstract says "non-linear regression analysis of 'in vivo' brain dialysis data, considering
  a simple model of diffusion"; "flow regression" and "an extrapolation to full recovery" are the pass's reading and
  are not in the abstract. (iii) Neither Lerma's nor Parsons and Justice's abstract says whether the animals were
  awake or anaesthetised (Parsons's is truncated at 250 words); the rows should say "state not given in the
  abstract", since Ding et al. show K+ and pH moving with state.
- **N12. Rounding.** 0.853 / 0.324 = 2.6, not 2.7 (4.2, last bullet). Every other figure recomputed here agrees
  (list in the log, step 13).
- **N13. Second sources (the manual-curation rule).** Most valued rows rest on one source and say "none read" or
  "see note"; the rule asks that such a row also say which second sources were tried. Second sources exist in the
  pass's own material and could be entered: Granerud 2025 for the four Reinstrup rows (and it adds zero-flow values,
  glucose 1.57 ± 0.76 and lactate 5.10 ± 1.37 mM from Abi-Saab 2002, which widen the gap to the 0.8 mM tissue
  lactate that the record rightly does not read as a gradient); Ren 2015's β-ATP 2.82 ± 0.25 and α-ATP 3.09 ± 0.23
  are relative to the assumed 3 mM and are not a second measurement of ATP, as the table says.
- **N14. Options 6 and the tier-3 plan against the physiology rule.** Option 6 offers the pump-leak model's values
  or the measured ones as an even choice; under CLAUDE.md the measured ones are the default and keeping the model's
  (for one consistent set in the electrical layer) is the numerical choice that needs a recorded justification. It
  mentions K+ only; the table's own note has Ca2+ outside at 2.0 mM in code against 1.49 to 1.56 mM in the code
  comment's second source. Tier 3's stand-ins (cerebrospinal fluid for interstitial fluid; a non-brain cell line for
  brain cells) are plans only and "to be appraised", which is right; the appraisal should test them against the
  record's own finding that compartments differ by orders of magnitude (cerebrospinal fluid is a third compartment),
  and each use would need its justification recorded.

## 3. Conclusion by conclusion

| Conclusion of the record | Verdict | Why |
|---|---|---|
| Energy pools (4.1): Zhu 2021 and Ren 2015 values; agreement within 10%, 20%, 1.7-fold | Stands | Values re-read in both sources. Ren's are relative to an assumed 3 mM, as the record says. Pi "within 20%" compares Ren's intracellular pool with Zhu's unseparated Pi (the table says so; 4.1 does not) |
| 1H-MRS table (4.1) | Stands, with N8 | Table 3 re-read; mM per tissue volume, water-scaled, corrected for cerebrospinal fluid |
| Human extracellular values (4.1) | Stands after B4 | Unit confirmed micromolar; n for glutamate is 4; no recovery correction, so glucose, lactate and pyruvate are lower bounds |
| Rat dialysis amino acids, dopamine, adenosine (4.1) | Stands for Lerma and Parsons (N11); **B3** for adenosine | Abstracts only; state of the animals not given |
| Receptor-current glutamate (4.1, 4.3 point 1) | Stands as a slice measurement (N9) | The in-vivo step is the authors' suggestion |
| K+ and pH outside cells (4.1, section 5) | Stands | Ding 2016 re-read: 4.00 (no net flux), 4.16 (microelectrode), 3.44 asleep, 3.26 isoflurane; pH 7.39 |
| Acetyl-CoA and the worked e (4.2) | Stands as an illustration, with N7 | Km values and the review's summary re-read; spread across the review's own table not reported |
| Tissue-to-extracellular ratios (4.2) | Stands | Marked cross-method and cross-species; consistent with Lerma's own "> 2000" and "< 100" |
| "Compartment matters by orders of magnitude ... and by 2.8-fold for Pi" (section 5) | **B1** for Pi; the rest stands | See B1 |
| "Region matters modestly" (section 5) | Weak | One grey and one white voxel, plus Guo 2024's qualitative statement; Emir 2012 reports significant differences across six regions, numbers unread, as the record says. "Modestly" is not yet shown |
| Cell class not settled (4.3 point 3) | Stands | Correctly declines cell lines as cell classes |
| Free against total (4.3 point 2, section 6) | Stands for NADH; **B2** for ATP | See B2 |
| A group value is not supported (section 6, option 5) | Stands only for the pass's groups (N5) | |
| Free Mg2+ not sourced (section 1, 4.3 point 4) | Superseded by N1 | A derived value exists |
| Section 8, the repository refusal | Not established (N4) | |

## 4. Rules of CLAUDE.md

- **Closest to physiology unless justified.** The record names the free concentration in the enzyme's compartment
  and cell as closest to physiology and marks every tissue total on a `c` copy as an assignment. Gaps: N3, N14, B2.
- **One method across the populations compared.** Section 3's family table is the right frame, and cross-family
  numbers are marked method-dependent where they are compared (lactate, creatine, the ratios). Gaps: N10, and the
  marking owed in option 2 (N9). Species (human for families A and B, rat and mouse for C to F) is recorded per row;
  it is a second non-uniformity the options do not mention.
- **No gene by analogy.** No gene is placed on any edge. The worked example names two enzymes from the review's
  table and assigns no gene.
- **A measurement carries its graph.** Followed: no graph, stated at the top, with the Human-GEM version and the
  pin mismatch.
- **Specifying, not learning.** No learned parameter is proposed.
- **Source rules.** No preprint is relied on. Nine works rest on abstracts (the Opus check's N1) and say so; the
  S0 values taken from abstracts (Reinstrup, Lerma, Herman and Jahr, Parsons and Justice, Ballarin) lack conditions a
  full text would give, which is a reason to read the full texts before any of them is used, not a fault of the
  record. The 500 and timeout answers were retried on the same host. The Consensus search was used for discovery and
  abstracts only, and Pouwels and Frahm was read again through BioC. Licences are left to the Opus step, as they
  should be. Second sources: N13. The refusal: N4. The word the owner asked not to be used does not occur in the
  record, the table or the log.

## 5. Sources that should have been tried

Opened in this check: Granerud et al. 2025 (B4, N13) and the full text of Ren et al. 2015 for its equations and
Table 1 shifts (B1, B2, N1).

Named from the checker's memory and **not opened here**; each is a lead for the second tier-1 pass, whose reader
confirms that the work exists and says what is claimed before anything is taken from it:

- Free ADP and free AMP: 31P-MRS papers that derive free ADP from the creatine kinase equilibrium (the record's two
  31P sources hold PCr, ATP and pH, the inputs to that calculation; neither prints ADP).
- Extracellular glutamate: the reviews that set the dialysis and receptor-based values against each other
  (compartments of extracellular glutamate; tonic glutamate measured by receptor current in other preparations), and
  in-vivo enzyme-electrode measurements, a fourth method family the record does not list.
- Free NAD+ and free NADH: genetically encoded sensor measurements in cells (not brain), and the classical estimate
  of the free cytosolic ratio from the lactate-to-pyruvate ratio, for which the record already holds an
  extracellular ratio (23 ± 4) it does not use.
- Dopamine by no net flux: the modelling literature on whether no net flux underestimates a transmitter with fast
  uptake, which is the stated reason for the uniform-method rule's exception.
- Vesicular glutamate: the full text of Burger et al. 1989 and the quantitative vesicle literature.
- The full texts of the five abstract-only works whose values are in the table.

## 6. What was not checked

Whether the Human-GEM ids are right (the Opus check did that); licences; the code's ion values and their sources
(Düsterwald et al. 2018, Raimondo et al. 2015), which the record did not re-read either; Guo et al. 2024, Tkáč et al.
2009, Emir et al. 2012 and Hutchinson et al. 2015 beyond the passages the Opus check compared; any K value.

According to PubMed, the two works read through its connector or services in this check are Ren, Sherry and Malloy
2015 ([doi 10.1002/nbm.3384](https://doi.org/10.1002/nbm.3384)) and Granerud et al. 2025 (PMID 40055196).
