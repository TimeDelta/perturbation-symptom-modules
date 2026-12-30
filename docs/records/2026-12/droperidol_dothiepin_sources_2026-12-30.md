# Droperidol and dothiepin: reading the owner-supplied primary papers (30 December 2026)

Passes on Fable 5.2, except the Attia 2014 subsection and the closing recommendation, which the session wrote on
Opus 5 on the owner's ruling of 30 December 2026 and which are flagged where they begin; a Fable recheck of those is
owed. Checkout commit `5a6b8f63`, branch `main`. No commit, push or edit of code, configs or decision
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

### Attia et al. 2014, Chem. Pharm. Bull. 62(2), 176-181 (PMID 24492587)

**Written on Opus 5, not on Fable, on the owner's ruling of 30 December 2026.** Asked whether to finish this one
subsection on another model, keep retrying Fable or leave it, the owner chose "Finish this one on Opus, flagged" on a
decision card, under the standing waiver for "Research the owner lets run on another model", which covers "One turn's
work, named". **A Fable pass rechecks this subsection before anything is built or claimed from it**, as that rule
requires. Four Fable passes were lost to a model change on this subsection, two of them after reading the paper in
full, which is why the owner was asked. The paper was read again here from page 1 to page 6 rather than written up
from the stopped passes' notes, and every number and quotation below was taken from this reading; where a stopped
pass's note differs, the difference is stated.

File: `Attia_2014_CPB_CYP2C19_2C9_TCAs.pdf`, SHA-256
`3e240ab0932451ddcf8900b0600a2436cf2ec77f87ce13144fbc7ba62c5f1596`.

- **Enzymes named for dothiepin (DOT) itself**: **CYP2C19 and CYP2C9 only.** CYP2D6 and CYP3A4 are not tested in
  this paper, so it neither confirms nor touches the 2012 paper's findings for them. The enzymes examined are the
  two wild types and four engineered reciprocal mutants, CYP2C19 E72K and E241K and CYP2C9 K72E and K241E, whose
  purpose is to locate the residues behind the two isoforms' different substrate specificity (abstract, p176: "we
  focused on the roles of two amino acids, residues 72 and 241").
- **Which step**: the **parent compound**. Kinetics are measured on dothiepin itself and no enzyme is assigned to any
  named metabolite, so each enzyme acts on the parent for the purpose of rule 9.97.
- **Evidence kind (marked, not decided): the same purified recombinant system as the 2012 companion, with no
  microsomes, no chemical inhibitor and no antibody.** Methods, p177: the mutations "were introduced using the
  QuikChange (Stratagene) site-directed mutagenesis kit", "*Escherichia coli* strain BL21 Gold (DE3) was transformed
  with the plasmids, and WTs and mutants of CYP2C9 and 2C19 were expressed and purified as previously reported" -
  the citation for "as previously reported" is reference 1, which is the 2012 paper. So whether a recombinant-only
  result alone supports a clearing edge, the rule the owner has not settled, decides both papers together and not one
  of them.
- **A limit of this paper for the project's purpose**: four of its six enzyme preparations are engineered mutants
  that do not occur in people, so they say nothing about a human clearing edge. Only the two wild types bear on a
  row.
- **Figures stated** (Table 1, p178, "The Enzymatic Parameters for the Metabolism of AMI, IMI, and DOT by WTs and the
  Mutants of CYP2C19 and 2C9"), for DOT, Km in µM, Vmax in µM/min/µM of CYP, CLint in mL/min/µmol of CYP:
  - 2C19 WT: Km 79±9, Vmax 9.9±0.4, CLint 126±10
  - 2C9 WT: Km 253±33, Vmax 7.8±0.5, CLint 31±3
  - 2C19 E72K: Km 108±6, Vmax 9.3±0.2, CLint 86±6; 2C19 E241K: Km 82±4, Vmax 9.8±0.1, CLint 120±4
  - 2C9 K72E: Km 168±20, Vmax 8.2±0.4, CLint 49±2; 2C9 K241E: Km 229±19, Vmax 7.9±0.3, CLint 34±2
  So among the two wild types CYP2C19 is about four times CYP2C9 on intrinsic clearance for the parent.
- **The CYP2C19 figure for dothiepin is not a second measurement.** Table 1's DOT row for 2C19 WT prints the same
  values as the 2012 paper's Table 1 to every digit (Km 79, Vmax 9.9±0.4, CLint 126; the 2012 paper gives the Km
  error as ±8.9 where this one gives ±9), and the text, p178, introduces them as the earlier work: "Our previous
  study on AMI and DOT suggested that CYP2C19 WT can metabolize TCA drugs, and the Km value of 107 µM for IMI was
  similar to those for AMI and DOT, also the Vmax was 15 µM/min/µM of CYP, and the CLint was 140 mL/min/µmol of CYP,
  which was similar to that for DOT (126 mL/min/µmol of CYP)." Two readings are open on the paper alone, and this
  record does not settle them: either the table re-tabulates the 2012 measurement, or the group measured it again
  and reports the same mean and error, which is implausible. Either way **the two papers are not independent
  evidence for CYP2C19 on dothiepin**, which matters because the row counts them as two sources.
- **CYP2C9 on dothiepin is the paper's one new result for this compound**, and the authors say so, p179: "Further,
  IMI and DOT were also metabolized by CYP2C9, which is a novel observation." Its intrinsic clearance for the parent
  is 31±3, about a quarter of CYP2C19's.
- **Which of the three kinds of figure**: **none of the three cleanly.** An intrinsic clearance in mL/min/µmol of CYP
  is a rate per unit of enzyme, not a share of anything: it becomes a share only once each enzyme's hepatic
  abundance is applied, which is what the 2012 paper's Table 2 does and this paper does not. So a row citing this
  paper carries a rank and not a fraction, and decision 9.207 gains no sourced share from it. There is **no share of
  dose and no fold change of exposure** anywhere in the paper.
- **Fluphenazine**: **not named.** The three compounds are amitriptyline, imipramine and dothiepin; imipramine takes
  the place the 2012 paper gave fluphenazine. So the earlier sweep's expectation that both papers name fluphenazine
  holds for the 2012 paper only.
- **What the paper says about other enzymes** is about amitriptyline, not dothiepin, and so puts no gene on a
  dothiepin row under 9.97, p179: "A previous in vitro study indicated that AMI was metabolized primarily by
  CYP2C19 and 2D6, moderately by CYP1A2 and 2C9, and slightly by CYP3A4."
- **Against the proposed row**: it **confirms that CYP2C19 acts on the dothiepin parent** and makes it the stronger
  of the two enzymes tested, and it **adds CYP2C9 on the parent**, which the row lacks. It does not reach CYP2D6 or
  CYP3A4.

### What the dothiepin row should hold

Recommendations for the owner, who rules; nothing here is applied, and a Fable pass rechecks this section first.

1. **Keep the CYP2C19 clearing edge on the parent compound.** Both papers measure depletion of dothiepin itself and
   put CYP2C19 first among the enzymes each tests.
2. **Mark the row as one source, not two.** The two papers come from one group and the dothiepin CYP2C19 figure is
   the same measurement printed twice. The row's source count should say so, and the second sources tried should be
   named beside it, as the single-source rule asks.
3. **Mark the evidence as recombinant-panel-only.** Neither paper used human liver microsomes, a chemical inhibitor
   or an antibody. Whether that class alone supports an edge is the rule the owner has not settled, and this row
   should be ruled with the butorphanol-SULT2A1, hydroxyzine ADH4/ADH5 and pentazocine SULT1A3 cases rather than on
   its own.
4. **Leave the role at `contributing` rather than raising it.** The 2012 paper divides against itself: intrinsic
   clearance ranks CYP2C19 first, its own abundance-weighted simulation ranks CYP3A4 first with CYP2C19 second. No
   reading of these two papers makes CYP2C19 the main route.
5. **Consider three further rows on the parent, all flagged the same way**: CYP2D6 and CYP3A4 from the 2012 paper
   (intrinsic clearances 60 and 36 against CYP2C19's 126) and CYP2C9 from the 2014 paper (31). Under 9.202 none of
   these is a family, so each needs its own source, and each has one.
6. **No fraction for any of these rows.** Neither paper states a share of dose or a share of metabolism; what they
   state is a rate per unit of enzyme. If a share is wanted, the 2012 paper's Table 2 is the only route to one, and
   it rests on the enzyme-abundance figures of Shimada et al. 1994 rather than on either paper's own measurement.

### What was not checked

- The AGNP guideline's dothiepin citation slip (its reference 200 and the Table 7 reference) was not reopened here;
  the 29 December record's reading of it stands unverified by this pass.
- Reference 26 of the 2014 paper, cited for amitriptyline's enzymes, and reference 1, the 2012 paper's own source
  for the purification method, were not read.
- The 2012 paper was not reopened; its subsection above is the Fable pass's reading and its numbers were not
  recompared with the PDF, apart from the dothiepin CYP2C19 row of Table 1, which this subsection compares.
- The figures that are images were not read, and the text comes from the PDF's text layer, so the mechanical
  word-for-word check of every quotation is still owed.
- No `docs/references.bib` entry was built for either paper.
