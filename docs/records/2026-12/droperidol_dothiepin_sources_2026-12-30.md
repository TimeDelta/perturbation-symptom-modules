# Droperidol and dothiepin: reading the owner-supplied primary papers (30 December 2026)

Pass on Fable 5.2. Checkout commit `5a6b8f63`, branch `main`. No commit, push or edit of code, configs or decision
rows by this pass. Three PDFs read with `pdfplumber` from `python3 -I`; the files stay out of git (owner-supplied,
under `data/raw/owner_supplied/2026-12-29/`).

The rows this pass tests are in the resume sweeps, not in `proposed_clears_rows.csv` (which still shows droperidol
"label silent" and dothiepin "no source read"):
- Droperidol: CYP1A2, CYP3A4 (both role contributing), CYP2C19 (role minor) in
  `clearing_enzyme_coverage_resume_2026-12-23_rows_l.csv`, all three resting on agency product information.
- Dothiepin: CYP2C19 (contributing) in `..._rows_e.csv`, resting on the two Attia abstracts; UGT2B10 (contributing)
  on separate papers not in this pass's scope.

## Summary

**Droperidol - three rows UNSUPPORTED by the one primary paper.** Fang et al. 2015 (the only study of droperidol's
metabolism) is an in-vitro metabolite-identification study in pooled human liver microsomes with UPLC-QTOF MS. It
names **no enzyme** for droperidol itself and states the metabolic behaviour "remains unclear". It used no
recombinant enzyme, inhibitor or antibody, so it cannot attribute any metabolite to CYP1A2, CYP3A4 or CYP2C19. The
only CYP names in the paper are for the structurally related compounds haloperidol and domperidone, cited by analogy.
So the three droperidol rows still rest only on the Medsafe data sheet and the UK eMC SmPC; the primary literature
adds nothing and, if anything, underlines that the metabolising enzymes are unidentified. Evidence kind behind each
row: agency product information only (no primary evidence of enzyme identity).

| Enzyme | Page | Evidence kind in Fang 2015 | Step it acts on in Fang 2015 |
|---|---|---|---|
| (none named for droperidol) | p111-114 | HLM metabolite ID by UPLC-QTOF MS; no phenotyping | five phase I metabolites of the parent, enzyme not assigned |
| CYP3A4/5 | p111 | cited by analogy for haloperidol, not droperidol | haloperidol activation (not droperidol) |
| CYP3A | p112 | cited by analogy for domperidone, not droperidol | domperidone hydroxylation (not droperidol) |

### Droperidol detail (Fang et al. 2015, PMID 24590313)

- Abstract, p111: "The NADPH-supplemented phase I incubation system was used to elucidate the in vitro phase I
  metabolites. Five metabolites were detected after droperidol was incubated with phase I incubation mixture,
  including one hydrogenated droperidol, three oxidative metabolites, and one N-dealkylated droperidol".
- Introduction, p112: "To date, the metabolic behaviour of droperidol remains unclear."
- Introduction, p111-112, the only CYP attributions, both by structural analogy, not measured here for droperidol:
  "Haloperidol can undergo cytochrome P450 3A4/5-catalysed metabolic activation to its potentially neurotoxic
  pyridinium metabolite" and "One study also investigated the metabolism of domperidone, and CYP3A-catalysed
  metabolism into the hydroxylated metabolites was the major metabolic reaction (Simard et al. 2004)."
- Methods, p112: Table 1 heading "List of in vitro metabolites in human liver microsomes (HLM) incubation system";
  incubation "human liver microsomes (0.5 mg/mL), and droperidol (100 lm)" [um], pooled from "Human liver samples
  (n = 20, male Chinese, ages from 28 to 48)".
- Discussion, p113, generic P450 only: "droperidol is a tetrahydropyridine which can be dehydrogenated by P450 or
  peroxidases to dihydropyridine and pyridinium compounds which are known to be toxic."
- No fraction, no rank, no fold change for any enzyme (decision 9.207: no figure of any of the three kinds).
- Acts on the parent: the five metabolites are of droperidol itself, but no enzyme is assigned to any of them.
- Against the rows: Fang does not reach CYP1A2, CYP3A4 or CYP2C19. It neither confirms nor contradicts them; it
  leaves the enzyme identity open. The rows remain on agency product information alone.

## Dothiepin (dosulepin): the two Attia papers

Both papers are owner-supplied PDFs under `data/raw/owner_supplied/2026-12-29/`, read in full with `pdfplumber`
on 30 December 2026. Neither carries Creative Commons terms; each states only "© 2012 The Pharmaceutical Society
of Japan" / the 2014 equivalent, so quotations here are short and attributed. The two papers share the Osaka
University / Minia University group (Attia, Yamashita, Uno and colleagues), so **they are not two independent
sources**; the 2014 paper extends the same purified-enzyme system.

### Attia et al. 2012, Chem. Pharm. Bull. 60(12), 1544-1549 (PMID 23018445)

File: `Attia_2012_CPB_CYP_three_CNS_drugs.pdf`, SHA-256
`740a9ccd1a8ca4d6d969490d66cb9c9d4b3f41fbf2d5bfbf5b01d0c429215c44`.

- **Enzymes named for dothiepin (DOT) itself**: CYP2C19, CYP2D6 and CYP3A4. All three were measured; all three
  metabolise DOT in this system.
- **Evidence kind (marked, not decided): a recombinant enzyme panel, purified, with no microsomes, no chemical
  inhibitor and no antibody.** Methods, p1545: the enzymes were "designed, synthesized, and ligated into
  pET3a-based expression vector (pBEX)" and expressed in *Escherichia coli*, then purified; kinetics used "the
  purified CYP 2C19, 2D6, and 3A4 at various substrate concentrations from 25 to 400 µM". The readout is
  substrate depletion, not metabolite formation (Discussion, p1547: "we monitor the decrease in substrate
  concentration"). Only three isoforms were tested, so the panel is not a survey of all hepatic enzymes.
- **Which step**: the **parent compound**. Depletion of dothiepin itself is what is measured, so each enzyme acts
  on the parent. The paper does not assign any named enzyme to a named metabolite; the metabolites appear only in
  the introduction, p1544, as background: DOT "is extensively metabolized after oral dosing into three major
  metabolites, northiaden, northiaden-S-oxide and dothiepin-S-oxide". One mechanistic inference is offered but
  marked as speculation, Discussion, p1548: "It could be explained as 2D6 could be responsible for DOT
  sulfoxidation (the metabolic pathway which is not involved in AMI metabolism)" - this is the authors'
  explanation of a higher Vmax, not a measured metabolite assignment.
- **Figures stated** (Table 1, p1546, "The Apparent Kinetic Parameters for the Metabolism of AMI, FLU, and DOT"),
  for DOT, Km in µM, Vmax in µM/min/µM of CYP, CLint in mL/min/µmol of CYP:
  - 2C19: Km 79±8.9, Vmax 9.9±0.4, CLint 126
  - 2D6: Km 186±14, Vmax 11±0.4, CLint 60
  - 3A4: Km 276±107, Vmax 9.8±2.0, CLint 36
  So on intrinsic clearance the rank for the parent is **2C19 > 2D6 > 3A4**, and the text (p1546) says "2C19
  exhibited a higher metabolic activity for DOT".
- **A second, opposite figure in the same paper.** Table 2, p1548, "Simulated Rate of Drug Metabolism in Human
  Liver", weights each isoform by its share of hepatic enzyme content (2C19 5.0%, 2D6 1.5%, 3A4 30%, cited to
  Shimada et al. 1994) and an estimated hepatic concentration, giving a simulated in vivo rate for DOT of 1.9
  (2C19), 0.28 (2D6) and 3.4 (3A4) µM/h/µM CYP. The text, p1548: "simulated rates in Table 2 predict that 3A4
  plays a key role in the metabolism of DOT, although 2C19 also contributes significantly."
- **Which of the three kinds of figure**: CLint and the simulated rate are both **shares of metabolism in vitro**
  (the simulated rate is an in vitro-derived calculation scaled by enzyme abundance, not an observed share of
  dose and not a fold change of exposure). There is **no share of dose and no fold change of exposure** anywhere
  in this paper.
- **Fluphenazine**: yes, named throughout as FLU, the third compound of the comparison, alongside amitriptyline.
- **Against the proposed row** (dothiepin, CYP2C19 clearing edge, role `contributing`): the paper **confirms that
  CYP2C19 acts on the parent compound** and ranks it first on intrinsic clearance, so it supports a CYP2C19 edge.
  Whether the role should be `contributing` or something stronger is where the paper divides against itself: the
  CLint rank makes 2C19 the leading enzyme, the abundance-weighted simulation makes 3A4 the leading one with 2C19
  second. The row **lacks CYP2D6 and CYP3A4**, both of which this paper measures on the parent with clearances
  of the same order.
