# Progress log: droperidol and dothiepin sources (30 December 2026)

Pass on Fable 5.2 (claude-fable-5-2). Checkout at commit 5a6b8f63, branch main. Nothing committed by this pass.

## Step 1 (30 December 2026): rows read

- `proposed_clears_rows.csv` (8 December): droperidol "label silent", role unknown, no edge; dothiepin "no source read",
  role unknown, no edge. `configs/drug_clearing_enzymes.csv` holds no row for either.
- The rows the brief means are in the resume sweeps: droperidol CYP1A2 (contributing), CYP3A4 (contributing), CYP2C19
  (minor) in `clearing_enzyme_coverage_resume_2026-12-23_rows_l.csv`, all three resting on agency product information
  (Medsafe, UK eMC), which says of Fang 2015 "names no enzyme" from its abstract. Dothiepin CYP2C19 (contributing) and
  UGT2B10 (contributing) in `..._rows_e.csv`; the CYP2C19 row rests on the two Attia abstracts.
- AGNP record section 4.15: Table 1 "Dothiepin (dosulepin) CYP2C19, CYP2D6 – 200", CYP2C19 bold; Table 7 names
  N-desmethyldothiepin with CYP2C19, ref 867 (a donepezil paper); "a primary source is owed".
- PDFs open with a text layer: Fang 4 pages, Attia 2012 6 pages, Attia 2014 6 pages. SHA-256: Fang b415f235...,
  Attia 2012 740a9ccd..., Attia 2014 3e240ab0.... `data/raw/` is git-ignored.
- Next: read Fang 2015 page by page.

## Step 2 (30 December 2026): Fang et al. 2015 read in full (all 4 pages)

- Short communication, Eur J Drug Metab Pharmacokinet (2015) 40:111-114. Title "Elucidation of in vitro phase I
  metabolites of droperidol using UPLC-QTOF MS".
- Design: NADPH-supplemented phase I incubation with pooled human liver microsomes (HLM, n=20 male Chinese donors,
  0.5 mg/mL), droperidol 100 uM, 10 min, analysed by UPLC-QTOF MS. Table 1 "List of in vitro metabolites in human
  liver microsomes (HLM) incubation system": five metabolites (II hydrogenated, III-V oxidated, VI N-dealkylated).
- Names NO enzyme for droperidol's own metabolism anywhere. Introduction: "To date, the metabolic behaviour of
  droperidol remains unclear." The only CYP names are for the structurally related compounds by analogy: haloperidol
  "cytochrome P450 3A4/5-catalysed metabolic activation", domperidone "CYP3A-catalysed metabolism" (p111/112). Did NOT
  use recombinant enzymes, inhibitors or antibodies; no phenotyping, so cannot attribute any metabolite to a CYP.
- Discussion, p113: "droperidol is a tetrahydropyridine which can be dehydrogenated by P450 or peroxidases..." -
  generic "P450", no isoform.
- No share of dose, no share of in-vitro metabolism, no fold change. Abundance only in a supplemental figure (not in
  the supplied PDF).
- Verdict: Fang confirms the row curation_notes' own statement that it "names no enzyme". It does NOT support
  droperidol's CYP1A2/CYP3A4/CYP2C19 rows; those rest solely on the agency product information already cited. The
  three rows therefore stay UNSUPPORTED by primary literature; Fang adds that the metabolising enzymes are unidentified.
- Next: droperidol finished. Begin dothiepin: read Attia 2012, then Attia 2014.

## STOP (30 December 2026): model fell back from Fable to Opus 4.8

A system notice changed this pass's model from Fable 5.2 to Opus 4.8 after Step 2. Reading papers and turning them
into claims is research, which runs on Fable only, so the pass stops here and finishes nothing on the other model.

Saved and complete at the stop:
- Progress log Steps 1-2 (this file).
- Report file: full droperidol section written and verified against the PDF (summary, table, detail with
  quotations). Droperidol is DONE.
- Fang et al. 2015 read in full; it names no enzyme for droperidol; the three droperidol rows stay unsupported by
  primary literature and rest on agency product information alone.

NOT done (left for a Fable pass to resume from this log):
- Dothiepin entirely: Attia et al. 2012 (PMID 23018445) and Attia et al. 2014 (PMID 24492587) NOT yet read by this
  pass. The CYP2C19 dothiepin row and the AGNP record's section 4.15 still await their primary reading. Both PDFs are
  on disk under data/raw/owner_supplied/2026-12-29/ with SHA-256 recorded in Step 1.
- Report "what I did not check" section and the dothiepin half of the report.

## STOP (30 December 2026, second time): model fell back from Fable to Opus 4.8 during the dothiepin resume

This restarted pass began on Fable 5.2, read the predecessor's log and droperidol report, then a system notice
changed the model from Fable 5.2 to Opus 4.8. Reading papers and turning them into claims is research (Fable only),
so the pass stops here and finishes nothing on the other model. No committed finding was written from the Attia
papers; the dothiepin report section is still NOT written.

Saved and complete at this stop:
- Steps 1-2 and the droperidol report section from the first pass (unchanged; not re-read the droperidol paper).
- Orientation only, done before the fallback: re-read AGNP record section 4.15 (confirms the citation-slip picture:
  ref 200 = Yu 1986 PK study, Table 7 ref 867 = Zhong donepezil paper); read both dothiepin rows in
  `clearing_enzyme_coverage_resume_2026-12-23_rows_e.csv` (CYP2C19 contributing, resting on the two Attia abstracts;
  UGT2B10 contributing, out of scope); verified both PDFs' SHA-256 match Step 1 (Attia 2012 740a9ccd..., Attia 2014
  3e240ab0...).

NOT done (left for a Fable pass to resume from this log):
- The dothiepin reading itself as a committed finding. The two Attia PDFs were only partly opened (pages 1-2 of each)
  for orientation before the fallback; no enzyme/role/evidence-kind finding was logged or written, and the methods,
  results tables and the CL(int)/kinetic values on pages 3-6 of both papers were NOT read into the record. A Fable
  pass must read both papers in full, page by page, and write the dothiepin report section and the "what I did not
  check" section.

## 30 December 2026 - third pass, stopped by a model change

- Read `data/raw/owner_supplied/2026-12-29/Attia_2012_CPB_CYP_three_CNS_drugs.pdf` in full, all 6 pages, with
  `pdfplumber` under `python3 -I`. SHA-256 of the PDF:
  `740a9ccd1a8ca4d6d969490d66cb9c9d4b3f41fbf2d5bfbf5b01d0c429215c44`. Extracted text left at
  `/tmp/attia_txt/a2012.txt` (scratch, not committed, lost with the container).
- Wrote the dothiepin section heading and the whole Attia 2012 subsection into
  `docs/records/2026-12/droperidol_dothiepin_sources_2026-12-30.md`, appended after the droperidol section, which
  was not touched. That subsection is complete: enzymes named (CYP2C19, CYP2D6, CYP3A4), evidence kind marked
  (purified recombinant enzyme panel, substrate depletion, no microsomes, no inhibitor, no antibody), step
  (parent compound), Table 1 kinetics, the opposing Table 2 abundance-weighted simulation, the kind of figure,
  fluphenazine confirmed present, and the reading against the proposed row.
- **Not done**: `Attia_2014_CPB_CYP2C19_2C9_TCAs.pdf` was never opened. No 2014 subsection exists, and the
  section has no closing recommendation covering both papers.
- **Stop reason**: partway through this pass a system notice changed the model from Fable 5.2 to Opus 5. Under
  CLAUDE.md, "Models", research runs on Fable only, so the pass stopped here and finished nothing on the other
  model. The Attia 2012 subsection above was written while still on Fable.
- **Next step for a restarted pass**: read `Attia_2014_CPB_CYP2C19_2C9_TCAs.pdf` whole on Fable, write its
  subsection in the same shape, then add a closing recommendation for the row and a note on the two papers'
  shared authorship.

## Stop note (30 December 2026, second restart) - model changed off Fable

A restarted pass read `Attia_2014_CPB_CYP2C19_2C9_TCAs.pdf` whole with `pdfplumber` (SHA-256
`3e240ab0932451ddcf8900b0600a2436cf2ec77f87ce13144fbc7ba62c5f1596`) and extracted the figures it needs into
scratch under `/tmp/attia14/` (per-column text; lost with the container, not committed). Partway through, a
system notice changed the model from Fable 5.2 to Opus 4.8. Under CLAUDE.md "Models", research runs on Fable
only, so this pass stops here and finishes nothing on the other model.

**What was saved to disk before the stop:** nothing new in the record file. The Attia 2014 subsection was **not**
written. `droperidol_dothiepin_sources_2026-12-30.md` is unchanged from the previous pass (droperidol section,
dothiepin heading and Attia 2012 subsection only). No closing recommendation was added.

**What the read established (held only in this pass's working notes / scratch, to be re-derived on Fable):**
- Enzymes measured for dothiepin (DOT): **CYP2C19 and CYP2C9 only** (wild-type and reciprocal residue-72/241
  mutants). CYP2D6 and CYP3A4 were **not** tested in this paper.
- Same purified recombinant system as the 2012 paper: WTs and mutants expressed in *E. coli* BL21 Gold (DE3),
  purified, with purified CPR added; no microsomes, no inhibitor, no antibody. Methods "as described
  previously" (ref 1 = Attia 2012). Readout = enzyme kinetics (Km, Vmax, CLint), on the **parent compound** DOT;
  no metabolite assignment.
- Table 1 (p178), DOT: 2C19 WT Km 79+/-9, Vmax 9.9+/-0.4, CLint 126+/-10; 2C9 WT Km 253+/-33, Vmax 7.8+/-0.5,
  CLint 31+/-3 (mL/min/umol of CYP). 2C19 E72K lowers DOT CLint to 86; E241K ~120.
- The 2C19 WT DOT numbers are **identical to the 2012 paper's** (126) and are re-cited from ref 1, not an
  independent re-measurement; text (p178): IMI CLint "was similar to that for DOT (126 mL/min/umol of CYP)".
- CYP2C9 metabolising DOT is flagged new: p178, "IMI and DOT were also metabolized by CYP2C9, which is a novel
  observation."
- Figure kind: CLint = share of metabolism in vitro. No share of dose, no fold change of exposure.
- Fluphenazine: **not named**. The 2014 trio is amitriptyline, imipramine and dothiepin (FLU of the 2012 paper
  is replaced by IMI).

**Next step for a restarted Fable pass:** write the "Attia et al. 2014" subsection in the same shape as the 2012
one from the figures above (re-checking each quotation against the saved PDF), then add a closing recommendation
for the row on both papers together and a "what I did not check" line. Leave the droperidol section and the 2012
subsection untouched.

## Stop note (30 December 2026, third restart) - model changed off Fable before any writing

This restarted pass began on Fable 5.2 and did orientation only: read `CLAUDE.md`, this progress log in full, and
the existing dothiepin section (heading plus the Attia 2012 subsection, ending at line 101) of
`docs/records/2026-12/droperidol_dothiepin_sources_2026-12-30.md`; verified the 2014 PDF's SHA-256 still matches
Step 1 (`3e240ab0932451ddcf8900b0600a2436cf2ec77f87ce13144fbc7ba62c5f1596`). Before the first page of
`Attia_2014_CPB_CYP2C19_2C9_TCAs.pdf` was opened, a system notice changed the model from Fable 5.2 to Opus 5.
Under CLAUDE.md "Models", research runs on Fable only, so this pass stops here and finishes nothing on the other
model.

**Saved to disk at this stop:** nothing new. `droperidol_dothiepin_sources_2026-12-30.md` is unchanged (droperidol
section, dothiepin heading, Attia 2012 subsection; 101 lines, no Attia 2014 subsection, no closing recommendation,
no "what was not checked" line). No quotation or number from the 2014 paper was checked by this pass, and no
scratch extraction of it was made.

**Next step for a restarted Fable pass:** unchanged from the previous stop note - read
`Attia_2014_CPB_CYP2C19_2C9_TCAs.pdf` whole on Fable, a page at a time with `pdfplumber` under `python3 -I`,
checking each number and both quoted phrases ("a novel observation"; the CLint sentence on p178) word for word;
write the "Attia et al. 2014" subsection after the 2012 one in the same shape; then the closing recommendation for
the dothiepin row on both papers together and a "what was not checked" line. Leave the droperidol section and the
2012 subsection untouched.

## 30 December 2026, the session on Opus 5, under the owner's waiver

The owner chose "Finish this one on Opus, flagged" on the decision card after four Fable passes were lost to a model
change on this one subsection. So the session read `Attia_2014_CPB_CYP2C19_2C9_TCAs.pdf` itself, pages 1 to 6, with
`pdfplumber`, and wrote the "Attia et al. 2014" subsection, the closing recommendation and the "what was not checked"
list. Every number in that subsection comes from this reading, not from the stopped passes' notes.

Two corrections to those notes, both checked against the PDF:
- The sentence "Further, IMI and DOT were also metabolized by CYP2C9, which is a novel observation." is on journal
  page 179, not 178. Table 1 is on page 178.
- A stopped pass recorded that the 2014 paper's dothiepin CYP2C19 value "is literally the 2012 value re-cited". The
  paper does not say that outright: Table 1 prints 126±10 with its own statistics, while the text introduces the
  figure as "Our previous study". Both readings are left open in the record, and either way the two papers are not
  independent evidence.

**Owed: a Fable pass rechecks the 2014 subsection and the recommendation before anything is built or cited from
them.** That is the condition of the waiver and not a formality: the numbers are the session's own reading.
