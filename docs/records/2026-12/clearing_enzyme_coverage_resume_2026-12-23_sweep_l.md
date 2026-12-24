# Clearing-enzyme coverage, wider-search sweep, pass L: droperidol (24 December 2026)

**Class: record. The pass proposes; it rules nothing. Nothing here is built, committed to a config or ruled.**
It is the last of the sibling sweeps of `epmc_wide_digest.txt`, continuing
`clearing_enzyme_coverage_resume_2026-12-23.md`. Its log is
`clearing_enzyme_coverage_resume_2026-12-23_sweep_l.progress.md`, written from the first step; its rows are in
`clearing_enzyme_coverage_resume_2026-12-23_rows_l.csv` (three rows, MD5 `de1df1f14ff7f456df886955143d4c03`), in the
column order of the shared rows file, for the session to merge; its fetches are
`clearing_enzyme_coverage_resume_2026-12-23/pages_index_l.tsv` (18 lines). No shared or sibling file was edited.
Nothing is committed or pushed.

## Status: finished on Fable

Every step ran on **Fable 5.2** (`claude-fable-5-2`), as the system prompt stated; no model change was seen and no
reply was stopped by a classifier. The digest's SHA-256 (`8bede966...87207`) was checked. Requests: four Europe PMC
searches at one a second, all answered 200; one Medsafe, two eMC and ten Health Canada requests, and one guessed
HPRA address that answered 404. **No refusal** by a robots file or a human check was met. Three transient answers
were repeated on the same address and then answered: a timeout and a "Maintenance" page from Health Canada's product
database, and one connection reset. No permission request was made or timed out, and no page read carried text
addressed to an AI assistant.

## 1. What droperidol gave

| Enzyme | Result | What it rests on |
|---|---|---|
| **CYP1A2** | row, `contributing`, no fraction | Medsafe data sheet (Droleptan, AFT) + UK eMC SmPC (Panpharma); no literature |
| **CYP3A4** | row, `contributing`, no fraction | the same two documents; no literature |
| **CYP2C19** | row, `minor`, single source | UK eMC SmPC only ("to a lesser extent"); no literature |

## 2. The literature: nothing names an enzyme

"Nothing" means no abstract read names a member enzyme as clearing the medication; it is **not** a finding that none
does.

- **Digest part A** (`4b8da5bf2b81a279.txt`, 1 hit): PMID 9681092, a 1998 case report. Its P450 sentences are about
  fluoxetine inhibiting CYP2D6 and raising a tricyclic's concentration; droperidol enters only as a QT-prolonging
  agent given before surgery. **Part B** (`c543ffcb8cc4c19d.txt`, 2 hits): PMID 3306269 (theophylline poisoning;
  the P-450 sentence is about theophylline) and PMID 11217540 (a review of QT and antipsychotics, no enzyme named
  for this medication).
- **Four targeted searches** (`bcf81edada0c0717.txt`, 13 hits; `036d7d8ede0414a8.txt`, 3; `67806dc264e7735f.txt`,
  6; `f251c61a2eb5b73e.txt`, 8). The one paper on its metabolism is **PMID 24590313** (Fang et al. 2015, *Eur J Drug
  Metab Pharmacokinet*, DOI 10.1007/s13318-014-0185-x, abstract only read): an "NADPH-supplemented phase I
  incubation system" gave five metabolites, "one hydrogenated droperidol, three oxidative metabolites, and one
  N-dealkylated droperidol". It names no enzyme, and the abstract does not say what species the system came from.
  It agrees with the agency texts on the kind of reactions and supports no gene.

## 3. The agency documents

- **Medsafe, New Zealand** (Droleptan 2.5 mg in 1 mL Injection, sponsor AFT Pharmaceuticals, text revised 28 August
  2023; `https://www.medsafe.govt.nz/profs/datasheet/d/Droleptaninj.pdf`, saved `74e3ea485a75f90e.pdf`, SHA-256
  `74e3ea485a75f90ed67dfeabae259f1c9679ad73c5222fe85a3b16498d2f367f`). Section 4.4: "Substances inhibiting the
  activity of cytochrome P450 iso-enzymes (CYP) CYP1A2, CYP3A4 or both could decrease the rate at which Droperidol is
  metabolised and prolong its pharmacological action." Section 4.5: "Concomitant use of Droleptan with CYP1A2
  inhibitors and/or CYP3A4 inhibitors could decrease the rate of Droleptan metabolism and prolong its
  pharmacological action."
- **UK eMC** (Droperidol 2.5mg/ml Solution for Injection, Panpharma, PL 44124/0001, text revised 08/10/2024;
  `https://www.medicines.org.uk/emc/product/7310/smpc`, saved `82174a6169185edb.html`, SHA-256
  `82174a6169185edb561d0ad8ea0652e9a221dc2eab86a2618540fc82c00e6a8f`; an earlier copy reached through the site's
  search redirect is `6d0f5cb5f8ce4f9a.html`). Section 5.2: "Droperidol is extensively metabolised in the liver, and
  undergoes oxidation, dealkylation, demethylation and hydroxylation by cytochrome P450 isoenzymes 1A2 and 3A4, and
  to a lesser extent by 2C 19." Sections 4.4 and 4.5 carry the Medsafe sentence word for word.
- **Health Canada** (decision 9.34's route). Five products, all cancelled post market; one monograph is linked:
  DROPERIDOL INJECTION USP, Sandoz Canada, revised July 19, 2010 (`https://pdf.hres.ca/dpd_pm/00011054.PDF`, saved
  `1b034005f80ec2b0.pdf`, SHA-256 `1b034005f80ec2b04185be98569eac815ae1c59e50fb5f9f907f7bae2f26f77a`). It is **silent
  on the enzyme**: "Use with caution in patients with liver or kidney dysfunctions, as these organs are important in
  the metabolism and excretion of the drug." It neither supports nor contradicts the rows.
- **Size of the route.** Both documents give 1% of the dose excreted unchanged in urine and 11% in faeces, so
  metabolism is the main route; **no fraction is stated for any one enzyme**.

## 4. What the rows say, and their limits

- **The genes are named for this medication** by the documents themselves, so none is chosen by analogy.
- **Independence.** Two agencies and two holders, but the interaction sentence is identical in both, so they share a
  parent text. The rows count them as one kind of source (`n_sources` 2 is the count of documents, and the note says
  they are not two independent pieces of evidence). This is the same question as Q3 of the main record.
- **No primary study.** No reaction-phenotyping paper was found; the rows rest on product information alone and say
  so. The interaction sentence is worded "could", which reads as inferred from the enzymes rather than from a
  measured interaction.
- **A difference recorded, not settled.** CYP2C19 is named by the UK text only; Medsafe names two enzymes and does
  not mention it. That is silence, not contradiction; the row is `minor` and marked single-source.
- **Not written as a row.** Medsafe's section 4.5 says that inducers, smoking and alcohol "Theoretically ... may
  enhance the metabolic breakdown of neuroleptic agents": a class statement with no gene, so nothing is drawn from it.

## 5. Candidates waiting on an owner question

None new. The independence question above is Q3 as already put; if the owner rules that documents sharing a parent
text count once, `n_sources` for the CYP1A2 and CYP3A4 rows reads 1.

## 6. Still owed

- A primary source for any of the three enzymes: none was found in abstracts. The full text of Fang et al. 2015
  (subscription; not open access on Europe PMC) may name the incubation system and was not read.
- The terms of eMC (`medicines.org.uk`) are not in `docs/data_sources.md`; Medsafe's are. Verifying them is an Opus
  step (CLAUDE.md, "Models").
- The mechanical recheck of the rows' quotations on Opus; the pass's script already refused any quotation not
  literally in its saved copy. The shared `check_quotes.py` reads PDFs and JSON, not the saved eMC HTML.
- HPRA and the Australian product information were not read (the one HPRA address tried was a guess and answered
  404); either could show whether the CYP2C19 clause is in the parent text.
- The US label was not read again; its silence is taken from the 8 December record.
