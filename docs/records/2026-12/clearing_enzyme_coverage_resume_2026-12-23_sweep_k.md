# Clearing-enzyme coverage, wider-search sweep, pass K: dyclonine and fluphenazine (24 December 2026)

**Class: record. The pass proposes; it rules nothing. Nothing here is built, committed to a config or ruled.**
It is one of the sibling sweeps of `epmc_wide_digest.txt`, continuing
`clearing_enzyme_coverage_resume_2026-12-23.md`. Its log is
`clearing_enzyme_coverage_resume_2026-12-23_sweep_k.progress.md`, written from the first step; its row is in
`clearing_enzyme_coverage_resume_2026-12-23_rows_k.csv` (one row, MD5 `590d640148b9bbefe986b9804657a691`), in the
column order of the shared rows file, for the session to merge; its fetches are
`clearing_enzyme_coverage_resume_2026-12-23/pages_index_k.tsv` (20 lines). No shared or sibling file was edited.
Nothing is committed or pushed.

## Status: both medications finished on Fable

Every step ran on **Fable 5.2** (`claude-fable-5-2`), as the system prompt stated; no model change was seen and no
reply was stopped by a classifier. The digest's SHA-256 (`8bede966...87207`) was checked. Requests: six Europe PMC
searches at one a second, all answered 200; one openFDA request; ten Health Canada requests; one Medsafe and two
J-STAGE requests. **One refusal**, respected: J-STAGE's robots file disallows the PDF of Attia et al. 2012. No
permission request was made or timed out, and no page read carried text addressed to an AI assistant.

## 1. What each gave

"Nothing" means no source read names a member enzyme as clearing the medication; it is **not** a finding that none
does.

| Medication | Result | What it rests on |
|---|---|---|
| dyclonine | nothing | digest (2 hits, on proteins it inhibits and on frataxin) + two targeted searches (1 and 6 hits, none on its metabolism) |
| **fluphenazine** | **one row**: CYP2D6, contributing, no fraction | a Health Canada product monograph + one review (PMID 19902987); no primary study |

## 2. Dyclonine

Digest part A (`240237e2443a4f1b.txt`): PMID 41318105, a 2026 review whose enzyme sentence lists proteins the
medication inhibits, and PMID 25113747. Part B: no hit. Two targeted searches (`c798b5f49f8516fc.txt`, 1 hit;
`294581727aef96ed.txt`, 6 hits) returned papers on its targets, repurposing and one case report. No agency route was
taken: the US products are non-prescription lozenges and a topical solution, and their labels were not read by this
pass. **Still open for it**: an agency document and any older pharmacokinetic literature outside abstracts.

## 3. Fluphenazine

- **The row, CYP2D6 (`contributing`, no fraction stated).** Health Canada's monograph of pms-FLUPHENAZINE DECANOATE
  (`https://pdf.hres.ca/dpd_pm/00027464.PDF`, saved `8c8f03ff6d326ead.pdf`, SHA-256
  `8c8f03ff6d326ead49e293c6c966728e1bfb8e6b08fd5b846cf76ec4b53e4dcc`) reads: "Fluphenazine is metabolized by P450 2D6
  and is itself an inhibitor of this drug-metabolizing enzyme." The second source is a review, PMID 19902987 (Zhou
  2009), whose abstract lists the medication among antipsychotics "which are all metabolized by CYP2D6". The gene is
  named by both for this medication, so it is not chosen by analogy. **Neither source is a primary study, and the row
  says so.**
- **US labels are silent**: the first 20 of 45 current labels on openFDA (`37433e9d0a582c9a.txt`) carry no sentence
  naming a P450. A second Canadian monograph (Mylan, `f3b4f6ee04d1c3be.pdf`) carries none either.
- **The stopped pass's pointer, judged.** PMID 23018445 (Attia et al. 2012) tested recombinant CYP2C19, CYP2D6 and
  CYP3A4 on the medication and concludes that 2C19 is predominant for tricyclic antidepressants "but not on
  phenothiazine-related antipsychotic drugs". The abstract does not say which isoform is predominant for
  fluphenazine, so it supports no row; it is quoted beside the CYP2D6 row as a negative for CYP2C19 predominance. The
  full text would decide between 2D6 and 3A4 and could add a CYP3A4 row or a rank. It is free to read on J-STAGE but
  the site's robots file refused the PDF, so it is unread; the address for the owner is
  `https://www.jstage.jst.go.jp/article/cpb/60/12/60_c12-00719/_pdf`. The later dothiepin paper of the same group
  (2014) was not read again by this pass.
- **Recorded beside the row, not as rows.** Smoking is associated with a 2.33-fold increase in the clearance of the
  decanoate (PMID 2864156, a review; PMID 11524025 and 19794359 say the same without a size). No source read names an
  enzyme for that effect on this medication, so no CYP1A2 row is written. PMID 10460810 shows the medication inhibits
  CYP2D6 and CYP1A2 in human liver microsomes, which is inhibition, not clearance. PMID 37019360 concerns the
  hydrolysis of the depot esters (BChE, hCE1, hCE2), which forms the medication and does not clear it; whether those
  belong on the ester's own node is not this pass's question.
- **No disagreement between sources** was met for this medication.

## 4. Candidates waiting on an owner question

None.

## 5. Still owed

- The full text of Attia et al. 2012 (refused by robots; the owner can open the address above or supply the PDF).
- A second agency document for fluphenazine: one Medsafe address answered with a "Page not found" page; the UK and
  Australian product information were not tried.
- For dyclonine, an agency document.
- The mechanical recheck of the row's quotations on Opus (CLAUDE.md, "Models", step 2); the pass's script already
  refused any quotation not literally in its saved copy.
