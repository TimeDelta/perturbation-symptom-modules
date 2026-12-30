# Almotriptan's stated fractions checked against the two papers' own text and tables (30 December 2026)

Research pass on Fable 5.2 (`claude-fable-5-2`) throughout; repository at `5a6b8f63` (`main`). Progress log:
`almotriptan_fractions_checked_2026-12-30.progress.md`. Nothing here is ruled, built or committed; no row, config or
decision was edited. It answers item 7 of section 12.2 of `clearing_enzyme_coverage_2026-12-08.md` for almotriptan,
which decision 9.207 made load-bearing.

Sources, both read whole with `pdfplumber` (`extract_text(x_tolerance=1.2)`), owner-supplied and not committed:
- **Salva 2003**: Salva et al., Drug Metab Dispos 31(4):404-411, PMID 12642466,
  `data/raw/owner_supplied/2026-12-29/Salva_2003_DMD_almotriptan_liver_enzymes.pdf` (8 pages). Primary, in vitro.
- **McEnroe 2005**: McEnroe and Fleishaker, Clin Pharmacokinet 44(3):237-246, PMID 15762767,
  `data/raw/owner_supplied/2026-12-29/McEnroe_2005_ClinPK_almotriptan.pdf` (10 pages). Review.
Page numbers below are the journal's. No other paper was read and nothing was fetched.

## 1. Summary

**What the rows hold** (`proposed_clears_rows.csv` lines 13 to 15; `configs/drug_clearing_enzymes.csv` holds no
almotriptan row):

| Row | Role | `fraction_or_size` | Sources on the row |
|---|---|---|---|
| CYP2D6 | `contributing` | "P450 oxidation ~12% of the dose (3A4 and 2D6 together)" | FDA label alone |
| CYP3A4 | `contributing` | "P450 oxidation ~12% of the dose (3A4 and 2D6 together)" | FDA label alone |
| MAOA | `main` | "~27% of the dose" | FDA label; note names Salva 2003 and McEnroe 2005 |

**Verdict per row.**
- **MAOA, "~27% of the dose": confirmed** by McEnroe 2005, p. 241, as a **share of the administered dose from mass
  balance** (kind 1). Salva 2003 holds no such number. The primary behind it is a 1997 meeting abstract (McEnroe's
  reference 12), which Salva 2003 calls "unpublished data", so the figure rests on one sponsor study reported
  second-hand; the label and the review are probably two renderings of it (not verified here).
- **CYP3A4 and CYP2D6, "~12% of the dose": unfound in both papers.** Neither states a share of the dose for the
  P450 route. The figure is the label's alone and stays a single-source figure. What the papers do give for the two
  enzymes is of the other two kinds: an in-vitro split of one metabolite's formation (Salva, 80 per cent CYP3A4
  and 23 per cent CYP2D6 of M3) and exposure changes under inhibitors (McEnroe).
- **The even sharing of the 12 per cent between the two is contradicted by both papers as to rank.** Both rank
  CYP3A4 above CYP2D6 (McEnroe p. 240: "moderate degree" against "minor degree"; p. 241: "primarily CYP3A4"), and
  McEnroe reads the fluoxetine study as "a lack of significant contribution of CYP2D6 to the metabolism of
  almotriptan in vivo" (p. 243). The rows give both `contributing`. This is offered as a correction for the owner
  to weigh, not made: CYP2D6's role by these papers is `minor`, CYP3A4's `contributing`.

**The rows cover a part of clearance, not the whole.** 27 + 12 = 39 per cent of the dose is the metabolic part
that names an enzyme. The papers assign the rest as follows:
- **Unchanged in urine, the largest single route**: "Approximately 35–45% of the dose" (McEnroe p. 241) or
  "Approximately 50%" (McEnroe abstract, p. 237; the paper disagrees with itself). **This is renal and
  non-metabolic**: filtration plus "active tubular secretion" (pp. 237, 242). No transporter is named, so no gene.
- **Faeces, 12.7 per cent of the dose** (p. 240); neither paper says how much of it is unchanged.
- **Minor metabolites**, no share stated: N-demethylation (M4, "Several CYP isoforms"), N-oxidation (M5, FMO-3),
  the indole ethyl alcohol (M7) and the glucuronide of the indole acetic acid (M8, no UGT named).
- **Not recovered**: urine 75.7 + faeces 12.7 = 88.4 per cent of the dose, so 11.6 per cent is unaccounted for.

**Enzymes the papers name that the rows lack**: FMO-3 (named for N-oxidation, minor); aldehyde dehydrogenase (named
for two steps, isoform expressly not identified, so no gene under the no-analogy rule); CYP1A2, CYP2C8 and CYP2C19
(N-demethylation by recombinant enzyme only); CYP1A1 (dismissed by the authors as extrahepatic). Section 4.

## 2. Every figure, with page and kind

Kinds: **K1** share of dose from mass balance; **K2** share of metabolism in vitro; **K3** change of exposure under
an inhibitor; **PK** other pharmacokinetic figure, not a share of clearance by an enzyme.

| # | Figure as written | Paper, page, place | Kind | Share of what | Against the rows |
|---|---|---|---|---|---|
| 1 | "Approximately 27% of the dose is metabolised via monoamine oxidase-A" | McEnroe p. 241, text | K1 | administered oral dose, 14C study, n = 6 | confirms MAOA |
| 2 | "Approximately 35–45% of the dose is excreted in the urine unchanged" | McEnroe p. 241, text | K1 | administered dose | not on any row; renal |
| 3 | "Approximately 50% of an almotriptan dose is excreted unchanged in the urine" | McEnroe p. 237, abstract | K1 | administered dose | disagrees with #2 |
| 4 | urine "75.7% of the administered dose"; "12.7% of the dose was recovered in the faeces" | McEnroe p. 240, s. 1.1 and 1.3, text | K1 | administered dose, 1 week | not on any row |
| 5 | "approximately 50% of almotriptan elimination appears to be due to hepatic metabolism" | McEnroe p. 242, s. 2.3 | K1, derived by the authors | elimination | rows sum to 39 |
| 6 | CYP route: no number; "primarily CYP3A4" | McEnroe p. 241, text | none | - | "~12%" unfound |
| 7 | troleandomycin "90%", ketoconazole "80%", quinidine "23%" inhibition of M3 formation | Salva p. 406, text; p. 409 | K2 | formation of M3 in pooled microsomes at 100 µM | no row holds it |
| 8 | M2 formation also inhibited by "DDTC (57%) and sulfaphenazole (30%)" | Salva p. 406, text | K2 | formation of M2 | no row |
| 9 | M4: ketoconazole and troleandomycin "by 69 and 59%" | Salva p. 410, text | K2 | formation of M4 | no row |
| 10 | M6 "inhibited up to 70% by ketoconazole, but not by troleandomycin" | Salva p. 406, text | K2 | formation of M6 in microsomes | no row |
| 11 | CLint (µl/min/mg) microsomes M2 0.39, M3 0.89, M4 0.46, M5 0.14, M6 0.24, M7 0.24; mitochondria M6 0.67, M7 0.19 | Salva p. 408, Table 1 | K2 | per mg of each fraction; fractions not comparable | no row |
| 12 | Spearman r: M3 with CYP2D6 0.64, CYP3A4 0.69 and 0.74; M2 with CYP2D6 0.72; M4 with CYP3A4 0.88 and 0.89 | Salva p. 408, Table 2 | K2 (rank evidence) | 14 livers | no row |
| 13 | recombinant rates (pmol/min/nmol P450), M3: 1A1 124.3, 2D6 88.4, 3A4 48.8; M4: 1A1 178.9, 3A4 36.7, 1A2 34.6, 2D6 32.1, 2C19 27.9, 2C8 23.4 | Salva p. 408, Table 3 | K2 | per nmol P450, not scaled to liver | no row |
| 14 | FMO-3: Km "6.3 mM", Vmax "1.83 nmol/min/mg of protein" | Salva p. 407, text | K2 | recombinant | no row |
| 15 | moclobemide: clearance "decreased by 27%" | McEnroe p. 244, s. 2.5.2 | K3 | oral clearance | not the row's 27 |
| 16 | "moclobemide increased plasma concentrations of almotriptan by 37%" | Salva p. 411 | K3 | plasma exposure | same study as #15 |
| 17 | verapamil: differences "approximately 20% in all cases" | McEnroe p. 244, s. 2.5.4 | K3 | Cmax, AUC, V, oral clearance | no row |
| 18 | ketoconazole: AUC "increased by 57%", Cmax "increased 61%", renal clearance "reduced approximately 16%" | McEnroe p. 244, s. 2.5.5 | K3 | exposure | no row |
| 19 | fluoxetine: Cmax "approximately 18% higher"; clearance and AUC differences "<10%" | McEnroe p. 243, s. 2.5.1 | K3 | exposure | no row |
| 20 | CLPO 40 and CLR 16 L/h (young men); 39 and 16 (young women); 36 and 11; 29 and 9.0 (elderly) | McEnroe p. 243, Table III | PK | oral and renal clearance | - |
| 21 | renal clearance "generally >200 mL/min" | McEnroe p. 241-242, s. 1.4 | PK | - | - |
| 22 | plasma (µg equivalents/L) at 0.75–1.5 h and 3.4–6 h: LAS 31911 13.3, 14.9; almotriptan 53.2, 39.3; EX01-008 24.3, 20.1 | McEnroe p. 242, Table II | PK | pooled plasma, not dose | - |
| 23 | absolute bioavailability "approximately 70%" (abstract: "69.1%") | McEnroe pp. 237, 240 | PK | - | - |

## 3. Detail per figure

**3.1 MAOA, 27 per cent (figure 1).** McEnroe p. 241: "Based on the above data, the relative importance of various
routes of almotriptan can be considered in quantitative terms. Approximately 35–45% of the dose is excreted in the
urine unchanged. Approximately 27% of the dose is metabolised via monoamine oxidase-A to the indole acetic
metabolite. LAS 31911 is formed via CYP-mediated metabolism (primarily CYP3A4), and various routes form minor
metabolites." "The above data" is the 14C study: "six healthy male subjects who received a nominal dose of 25mg of
14C-almotriptan" (p. 240), cited to reference 12, "Salva` M, Palacios JM, Martinez-Tobed A. Metabolism of the novel
anti-migraine compound almotriptan (LAS 31416) in humans [abstract]. 6th European [...] ISSX meeting; 1997". So the
denominator is the **administered oral dose**, and the figure is K1. The paper gives no table of urinary
metabolites, so it cannot be seen whether the 27 per cent counts the indole acetic acid alone or also its
glucuronide (M8) and the alcohol (M7), which MAO-A also forms (Salva p. 407). Salva 2003 states the in-vivo result
only in words: "M2 and also M6 are the major metabolites of almotriptan in vivo (unpublished data)" (p. 409), and
"the inactive indole acetic acid metabolite that had been identified in vivo as the major metabolite" (p. 410).
The row's note quotation, "The predominant route of metabolism is via monoamine oxidase-A", is word for word on
McEnroe p. 237-238 (abstract). The role `main` is supported among metabolic routes; over the whole of clearance
the paper ranks renal function first: "the three main factors affecting almotriptan clearance in humans will be
(in decreasing relative importance) renal function, monoamine oxidase-A activity and CYP3A4 activity" (p. 241).

**3.2 A second "27%" of another kind (figures 15, 16).** McEnroe p. 244: "Almotriptan clearance in the present
study decreased by 27% in the presence of moclobemide (table I), which is entirely consistent with data suggesting
that approximately 27% of the almotriptan dose is eliminated via this route." This is K3 and is not the row's
figure; the equality is the authors' reading. Table I (p. 239) gives AUC 352 alone and 483 with moclobemide:
computed here, AUC ratio 1.372, so +37.2 per cent exposure and −27.1 per cent clearance. Salva's "37%" and
McEnroe's "27%" are therefore one measurement stated two ways, not a disagreement. A K3 figure under an inhibitor
of unknown completeness does not by itself measure a share, so 9.207's "sourced fraction" for MAOA should cite
figure 1, not figure 15.

**3.3 CYP3A4 and CYP2D6, 12 per cent (figure 6).** No sentence in either paper gives a share of the dose for
P450 oxidation or for LAS 31911 (M2). A search of the repository's records for the label sentence found the
figure only in the curation rows, so the label's wording was not re-read in this pass. What the papers give:
- K2, Salva p. 409: "quinidine inhibited pyrrolidine α-hydroxylation by 23%, which suggests that this fraction of
  M3 is attributable to CYP2D6, whereas ketoconazole inhibited M3 formation by 80%, being this fraction of M3
  formation attributable to CYP3A4." (The extracted glyph before "-hydroxylation" is unmapped in the PDF text
  layer; "α" is read from the context "hydroxylation of the α-carbon", p. 409, likewise unmapped.) The two add to
  103 per cent, the denominator is M3 formation alone, and the authors qualify it: "the substrate concentration
  (100 µM) was extremely high compared with pharmacological concentrations [...] (1.7 µM) [...] Consequently, the
  relative contribution of CYP2D6 and CYP3A4 to the formation of M3 may be different at pharmacologically relevant
  concentrations of almotriptan."
- Table 2 points partly the other way for the second step: "the oxidation of M3 to M2 only correlated with CYP2D6
  marker activity" (p. 407), and per nmol of recombinant enzyme CYP2D6 forms M3 faster than CYP3A4 (88.4 against
  48.8, Table 3).
- K3, McEnroe: verapamil "to a degree consistent with the modest contribution of CYP3A4" (p. 244; Table I AUC 268
  to 323, computed +20.5 per cent, clearance −17.0 per cent); ketoconazole AUC +57 per cent (Table I 312 to 490,
  computed +57.1 per cent), which the authors put down to "an increase in absolute bioavailability via inhibition
  of gut wall/hepatic first-pass metabolism" (pp. 244-245), with renal clearance also down 16 per cent, so it is
  not a clean CYP3A4 share; fluoxetine AUC 333 to 353 (computed +6.0 per cent).
So if 9.207 needs a split of the label's 12 per cent between the two enzymes, the papers supply a rank (CYP3A4
above CYP2D6) and one K2 ratio with the authors' own caveat, and no K1 split.

**3.4 The rest of the dose (figures 2 to 5, 20, 21).** Unchanged renal excretion is stated as the largest route:
"this is the predominant single mechanism of elimination. Renal clearance is mediated, in part, through active
tubular secretion, while the balance of the almotriptan dose is metabolised to inactive compounds" (p. 237); "the
renal clearance was generally >200 mL/min. This value exceeds the glomerular filtration rate" (pp. 241-242);
"Renal clearance, the main elimination pathway of almotriptan" (p. 244). Table III gives CLR/CLPO = 16/40 = 0.40
in young men (computed; 0.41, 0.31 and 0.31 in the other groups), which agrees with the 35 to 45 per cent of
figure 2 and less well with the abstract's 50 per cent. Urinary radioactivity (75.7) less unchanged compound (35
to 45) leaves 30.7 to 40.7 per cent of the dose as urinary metabolites, a range that holds the rows' 39.

## 4. Enzymes the papers name that the rows do not

| Enzyme as named | Step | Sentence | Note |
|---|---|---|---|
| FMO-3 | N-oxidation to M5 | "The N-oxidation of the 2-dimethylaminoethyl group of almotriptan was catalyzed by recombinant human FMO-3" (Salva p. 410); Fig. 2 of McEnroe p. 241 | named for the step; "minor metabolic reactions both in vitro and in vivo" (Salva pp. 410-411) |
| aldehyde dehydrogenase | M3 to M2; MAO aldehyde to M6 | "No further experiments were conducted to identify the human aldehyde dehydrogenase isoform that catalyzes the conversion of M3 to M2." (Salva p. 410) | ALDH3A2, ALDH1A1/ALDH9A1 and ALDH1B1/ALDH2 are listed only as possibilities: no gene is named for the step |
| CYP1A2, CYP2C8, CYP2C19 (and 2D6, 3A4, 1A1) | N-demethylation to M4 | "Six of ten P450s catalyzed the N-demethylation of the 2-dimethylaminoethyl group: CYP1A1, CYP1A2, CYP2C8, CYP2C19, CYP2D6, and CYP3A4." (Salva p. 407) | recombinant only; a minor route. The Discussion's list (p. 410) reads "1A2, 2C8, 2C19, 2D6, 2E1, and 3A4", but Table 3 shows 2E1 "N.D." and 1A1 active: the paper disagrees with itself |
| CYP1A1 | M3, M4, M5, M7 (recombinant) | "CYP1A1 probably contributes nothing to the formation of this metabolite because in humans it appears to be expressed only in extrahepatic tissues" (Salva p. 409) | dismissed by the authors |
| alcohol dehydrogenase | aldehyde to M7 | "but also by aldehyde dehydrogenase and alcohol dehydrogenase mediated metabolism" (Salva p. 407) | a possibility, no experiment, no isoform |
| MAO-B | M6, M7 | deprenyl "was a weaker inhibitor" (Salva p. 407) | not claimed as a contributor; the authors conclude MAO-A |
| (glucuronidation) | M6 to M8 | "M8 (ester glucuronide of M6)" (McEnroe Fig. 2) | no UGT named |

## 5. Where the two papers disagree (recorded, not settled)

1. **CYP2D6 in vivo.** Salva p. 411: "verapamil and fluoxetine modestly inhibited almotriptan clearance, a result
   consistent with the assignement of CYP3A4 and CYP2D6 as the enzymes responsible for the oxidation of the
   pyrrolidine moiety". McEnroe p. 243, on the same fluoxetine study: "fluoxetine had no substantial effect on
   the pharmacokinetics of almotriptan; this is consistent with a lack of significant contribution of CYP2D6 to
   the metabolism of almotriptan in vivo."
2. **What microsomes show.** McEnroe p. 240: "In vitro experiments in human microsomal preparations indicate that
   almotriptan is metabolised primarily via oxidation by monoamine oxidase-A." Salva p. 409 says the microsomal
   kinetics "suggest that at high substrate concentrations, the oxidation of the pyrrolidine ring is the
   predominant route", and that MAO activity in microsomes is a mitochondrial contaminant, so that oxidative
   deamination "is under-estimated"; its evidence for MAO-A is from mitochondria.
3. **Within McEnroe**: unchanged in urine 50 per cent (abstract) against 35 to 45 (p. 241); the moclobemide study
   has "Twelve healthy volunteers" (p. 243) against "7M, 7F" (Table I); and MAO-A is "predominant" (p. 238) yet
   almotriptan is "to some extent, metabolised by monoamine oxidase-A" (p. 243).

## 6. What this means for 9.207 (for the session; nothing decided here)

- The MAOA share is a K1 figure and can be marked so, source McEnroe p. 241, with the caveat of 3.1.
- The CYP figure is K1 by the label's wording but single-source, joint for two enzymes, and unsplit by any K1
  evidence; a split would be either even (contradicted in rank by both papers) or by the K2 ratio of 3.3.
- **Normalising the three rows to sum to one would treat 39 per cent of the dose as all of clearance.** The
  largest route is renal and takes no enzyme, so by the 8 December record's own convention it is a finding and
  not a gap; whether the shares are kept as shares of the dose (0.27, 0.12 jointly) is the modelling question.

## 7. What was not checked

- The FDA label's own sentences for "27%" and "12%" (set id 35617039-9f33-401b-bac3-8f85c65fa2c7) were not re-read;
  no saved copy carrying them was found by a search of `docs/` and `data/raw/`.
- McEnroe's reference 12 (the 1997 abstract) and reference 23 (Gras 2002), the Fleishaker interaction papers and
  the label were not read, so the composition of the faecal 12.7 per cent and what the 27 per cent counts stay
  unknown, as does whether the label's figures come from that same study.
- Figures 1 to 6 of Salva and Figure 1 of McEnroe are images; only their captions and McEnroe Fig. 2's text
  labels were read. No value was read off a curve.
- Quotations were copied from the `pdfplumber` text layer; Greek letters and a few symbols are unmapped there
  ("(cid:N)") and were restored from context (µ, α, γ). A mechanical word-for-word check on Opus is still owed.
- Arithmetic (AUC ratios, CLR/CLPO, sums) was run once in the session's analysis kernel from numbers typed from
  Tables I and III; the typed numbers were checked against the extracted text by eye only.
- The transporter behind the tubular secretion is not named in either paper and was not looked for elsewhere.
