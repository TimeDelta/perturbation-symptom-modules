# Progress log: almotriptan fractions checked against the papers' own tables (30 December 2026)

Pass on Fable 5.2 (`claude-fable-5-2`), repository at `5a6b8f63`. Report: `almotriptan_fractions_checked_2026-12-30.md`.

## Step 1 (30 December 2026): what the rows hold
- Read `clearing_enzyme_coverage_2026-12-08.md` lines 145-160 (roles, three kinds of figure) and 905-935 (O6).
- `proposed_clears_rows.csv` lines 13-15: CYP2D6 `contributing`, "P450 oxidation ~12% of the dose (3A4 and 2D6
  together)"; CYP3A4 the same; MAOA `main`, "~27% of the dose". Source of all three: the FDA label, set id
  35617039-9f33-401b-bac3-8f85c65fa2c7, effective 20170509; MAOA has a curation note naming Salva 2003 and McEnroe 2005.
- `configs/drug_clearing_enzymes.csv`: no almotriptan row (grep empty).
- Next: read Salva 2003 page by page with pdfplumber.

## Step 2: Salva 2003 read whole (8 PDF pages = journal pp. 404-411), pdfplumber `extract_text(x_tolerance=1.2)`
Scratch text under `/tmp/almo/` (not in the repository; re-extract from the PDF if lost).
- **No share of the dose anywhere in the paper.** The in-vivo statements are qualitative and cite "unpublished data"
  (p. 404 col. 2; p. 409 col. 2). The row's "~27% of the dose" and "~12% of the dose" are not in Salva 2003.
- p. 406 col. 2, Chemical Inhibition (text, no table): troleandomycin inhibited M3 formation "by 90%", ketoconazole
  "80%", quinidine "by 23%"; M2 also DDTC (57%), sulfaphenazole (30%); M6 inhibited "up to 70% by ketoconazole, but
  not by troleandomycin". Kind: in-vitro share of one metabolite's formation (M3) in pooled microsomes at 100 uM.
- p. 409 col. 2 Discussion: 23% of M3 "attributable to CYP2D6", 80% "attributable to CYP3A4"; caveat that 100 uM is
  far above the 1.7 uM seen at the highest dose so the relative contribution "may be different".
- p. 408 Table 1: Km/Vmax/CLint per metabolite. Microsomes CLint (ul/min/mg): M2 0.39, M3 0.89, M4 0.46, M5 0.14,
  M6 0.24, M7 0.24. Mitochondria: M6 0.67, M7 0.19.
- p. 408 Table 2: Spearman correlations (14 livers): M3 with DEXOD (2D6) 0.64*, DEXON (3A4) 0.69**, TSTH 0.74**;
  M2 with 2D6 0.72**; M4 with 3A4 0.88***, 0.89***, 1A2 0.59; M6 with 2E1 0.58*.
- p. 408 Table 3: recombinant P450 rates (pmol/min/nmol P450): M3 by 1A1 124.3, 2D6 88.4, 3A4 48.8; M4 by 1A1 178.9,
  1A2 34.6, 2C8 23.4, 2C19 27.9, 2D6 32.1, 3A4 36.7; M5 and M7 by 1A1 only; M2 and M6 by none. **2E1 is N.D. for M4
  in Table 3 although the Discussion (p. 410) lists 2E1 among the M4 formers and omits 1A1: internal inconsistency.**
- Enzymes named that the rows lack: FMO-3 (N-oxide M5; Km 6.3 mM, Vmax 1.83 nmol/min/mg, p. 407); aldehyde
  dehydrogenase (M3 to M2, and MAO aldehyde to M6; isoform not identified, p. 410, candidates ALDH3A2,
  ALDH1A1/ALDH9A1, ALDH1B1/ALDH2 named only as possibilities); CYP1A2, CYP2C8, CYP2C19 (M4, recombinant); CYP1A1
  (recombinant, dismissed as extrahepatic, p. 409); alcohol dehydrogenase (M7, mentioned as possible, p. 407).
- p. 411: "moclobemide increased plasma concentrations of almotriptan by 37%" - fold-change kind; verapamil and
  fluoxetine "modestly inhibited almotriptan clearance" (no number).
- Renal route: not stated in Salva.
- Next: McEnroe and Fleishaker 2005, all 10 pages.

## Step 3: McEnroe and Fleishaker 2005 read whole (10 PDF pages = journal pp. 237-246)
- p. 237 abstract: "Approximately 50% of an almotriptan dose is excreted unchanged in the urine; this is the
  predominant single mechanism of elimination. Renal clearance is mediated, in part, through active tubular secretion"
- p. 238 abstract: "The predominant route of metabolism is via monoamine oxidase-A, and cytochrome P450 (CYP)
  mediated oxidation (via CYP3A4 and CYP2D6) occurs to a minor extent." (the sentence the MAOA row's note quotes: confirmed)
- p. 240 s. 1.1 / 1.3 (text): 14C study, six healthy men, nominal 25 mg oral [ref 12, a 1997 meeting abstract]:
  urine 75.7% of the administered dose within 1 week; faeces 12.7%. Sum 88.4% recovered.
- p. 240 s. 1.3: MAO-A "primarily"; CYP3A4 "to a moderate degree"; CYP2D6 "to a minor degree" (in vitro, refs 12, 27).
- p. 241 Fig. 2 (scheme from Gras 2002): MAO-A then aldehyde dehydrogenase to M6, M8 = ester glucuronide of M6;
  FMO-3 to M5; "Several CYP isoforms" to M4; CYP3A4, CYP2D6 to M3, then aldehyde dehydrogenase to M2.
- p. 241 text: "Approximately 35–45% of the dose is excreted in the urine unchanged. Approximately 27% of the dose is
  metabolised via monoamine oxidase-A to the indole acetic metabolite. LAS 31911 is formed via CYP-mediated
  metabolism (primarily CYP3A4), and various routes form minor metabolites." **No number for the CYP route. The
  rows' "~12% of the dose" is in neither paper.** Rank of factors: renal function, MAO-A activity, CYP3A4 activity.
- p. 242 Table II: plasma concentrations only (ug eq/L): LAS 31911 13.3 / 14.9; almotriptan 53.2 / 39.3; EX01-008
  24.3 / 20.1 at 0.75-1.5 h / 3.4-6 h. Not a share of dose.
- pp. 241-242 s. 1.4: renal clearance "generally >200 mL/min", exceeds GFR, active tubular secretion.
- p. 242 s. 2.3: "approximately 50% of almotriptan elimination appears to be due to hepatic metabolism".
- p. 243 Table III: CLPO 40 L/h, CLR 16 L/h (young men); 39 and 16 (young women).
- p. 243 s. 2.5.1 fluoxetine: Cmax ~18% higher; clearance and AUC differences <10%; "lack of significant contribution
  of CYP2D6 to the metabolism of almotriptan in vivo".
- p. 244 s. 2.5.2 moclobemide: clearance "decreased by 27%" - "entirely consistent with data suggesting that
  approximately 27% of the almotriptan dose is eliminated via this route". Table I AUC 352 -> 483.
- p. 244 s. 2.5.4 verapamil: differences "approximately 20%"; renal clearance "the main elimination pathway".
- p. 244 s. 2.5.5 ketoconazole: AUC +57%, Cmax +61%, renal clearance reduced ~16%.
- Internal inconsistencies in McEnroe: unchanged in urine "Approximately 50%" (abstract) vs "35-45%" (p. 241);
  moclobemide study "Twelve healthy volunteers" (p. 243) vs Table I "7M, 7F".
- Next: check the saved FDA label text in the repository for where "12%" comes from; ratios from Table I; write report.

## Step 4: arithmetic and report
- Searched `docs/` and `data/raw/` for the label's "approximately 12% of the dose" sentence: only the curation rows
  hold the figure; no saved label text found. Label not re-read (out of scope).
- Ratios computed from Table I / III (analysis kernel run `run_q8dmgya8dcfya2pwrbrkaq7wkm`): moclobemide AUC ratio
  1.372 (+37.2%, clearance -27.1%); verapamil 1.205 (+20.5%, -17.0%); ketoconazole 1.571 (+57.1%, -36.3%);
  fluoxetine 1.060 (+6.0%); CLR/CLPO 0.40, 0.41, 0.31, 0.31; urine + faeces 88.4.
- Report written whole: sections 1 to 7. Disagreements between the papers in section 5.
- Model: Fable 5.2 from first step to last; no notice of a model change was received.
- Done. Nothing committed; no row, config or decision edited.
