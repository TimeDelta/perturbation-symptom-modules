# Clearing-enzyme coverage, sweep C of the wide digest (24 December 2026)

**Class: record. The pass proposes; it rules nothing. Nothing here is built, committed to a config or ruled.**
This is sweep C of the resumed pass of `clearing_enzyme_coverage_2026-12-08.md`: one of three sibling passes (A, B, C)
reading `epmc_wide_digest.txt` (item 6 (d) of that record's section 12.2) medication by medication. Sweep C's scope
was twelve medications and nothing else, in this order: prochlorperazine, thiothixene, tranylcypromine,
trihexyphenidyl, benperidol, dothiepin, ethotoin, methysergide, pergolide, procyclidine, secobarbital, thiopental.
The working log is `clearing_enzyme_coverage_resume_2026-12-23_sweep_c.progress.md`, written from the first step; the
rows file is `clearing_enzyme_coverage_resume_2026-12-23_rows_c.csv`. Sweep C wrote only its own four files, edited
no shared file, committed nothing. The sections below transcribe what Fable 5.2 read, as the log holds it.

## Status: the pass stopped when the model fell back from Fable

C-steps 0 to 4 ran on **Fable 5.2** (`claude-fable-5-2`), as the system prompt stated. During a later reply a **safety
classifier** stopped one message mid-way (the one about to paste several abstracts); its content was not reproduced
and the findings were rewritten more briefly into the log. Then a system notice changed the model to **Opus 4.8**
(`claude-opus-4-8`) just as the rows were to be written; CLAUDE.md, "Models", stops a research step whose model falls
back from Fable. Writing a row is research, so the pass stopped before writing any.

What that leaves:
- **Read on Fable:** all twelve medications' digest parts, with twenty follow-up Europe PMC searches (one request a
  second, 429/500/503 retried; all answered 200 except the Milani full-text route, below). Every reading is in the log.
- **Not written:** the rows file carries its header alone. Two dothiepin candidate rows stand ready for a later Fable
  pass (section 2 below). The grouping corrections of section 3 are stated for the session, not applied.

## Pages and sources

Every Europe PMC search went through the shared reader (`clearing_enzyme_coverage_resume_2026-12-23/fetch.py`, robots
file first, human checks reported as refusals, transient answers retried, never a cache or mirror), with its index
pointed at `pages_index_c.tsv` beside that folder, so sweep C did not touch the shared `pages_index.tsv`. Saved
responses are in `data/raw/public_pages/fable_2026-12-23_p5resume/`, named by the first 16 characters of the SHA-256,
out of git as every third-party page is. The digest read is that folder's `epmc_wide_digest.txt`, SHA-256
`8bede96690fb199d01534ce29fe3bffbfaa4093b94c13308133db1db74387207` (checked). No robots rule refused a fetch; the
refusals met are named below (ScienceDirect and the PMC article page for Milani's full text). No page carried text
addressed to an AI assistant.

## 1. The twelve, medication by medication (what Fable read; the log carries every saved-copy stem)

- **prochlorperazine** — candidate, not a row (question QC1). The label is silent (prior passes). The literature:
  PMID 28853295 (Tashiro 2018, 48 patients) says it is "largely metabolized ... by cytochrome P450s (CYPs)" (family)
  and that CYP2C19/CYP2D6/CYP3A5 genotype "did not affect" plasma levels; PMID 34407866 (Wong 2021, a case report,
  licence "cc by") calls it, in passing, metabolized by CYP2D6 and says its metabolism in the *41 allele "has not
  been studied". The one member named (CYP2D6) is a class statement in a case report; the one study measuring
  genotype found no effect. Recorded as a candidate with the question named, not a row.
- **thiothixene** — nothing; a negative on CYP2D6 recorded. PMID 9447478 (Guthrie 1997, ten volunteers): CYP2D6 "is
  not responsible for a high proportion of thiothixene clearance". PMID 1765572 (Ereshefsky 1991): clearance raised
  by enzyme inducers and smoking, lowered by inhibitors; no enzyme named. Reading CYP1A2 out of the smoking effect
  would be the pass's inference, not a source's, so no edge.
- **tranylcypromine** — family MAO named, no member, no edge. PMID 35279222 and PMID 37989204 (Ulrich, 2022/2025):
  "MAO is the main drug-metabolizing enzyme of (+)-TCP" and MAO "is also an enantioselective drug-metabolizing
  enzyme" of it (first enantiomer / first doses). No MAOA/MAOB split for its clearance; the same first author on the
  sources. Family case (question O11): grouping moves from "label silent" to "a source names a family"; no edge.
- **trihexyphenidyl** — nothing. Human pharmacokinetic and assay studies only (PMID 7658345, 4037749); metabolites
  named (N-oxide, hydroxy-), no enzyme.
- **benperidol** — nothing, and no agency document either. Human pharmacokinetic studies only (PMID 7701049,
  3366499, 1874880: clearance, bioavailability, a reduced metabolite, extensive first-pass). **No abstract names any
  enzyme, family or member, for benperidol.** With no US label, no Health Canada product and the UK route out of
  scope, benperidol stays wholly unsourced on the routes this pass may read.
- **dothiepin** — two candidate edges on human in-vitro sources (section 2).
- **ethotoin** — candidate, not a row (question QC2). The label names metabolites, no enzyme; PMID 10117, 6105055,
  42344 give routes (dealkylation, aryl hydroxylation) and pharmacokinetics, no enzyme. **PMID 2879902** (Hall,
  Guengerich, Branch, Wilkinson 1987, human liver microsomes) shows ethotoin as a competitive inhibitor of
  "mephenytoin 4-hydroxylase" and offers that the isozyme "is involved in the metabolism of the substrates under
  consideration" as a possibility. The enzyme is named by activity (no gene in the abstract), and ethotoin is shown
  as inhibitor and possible substrate, not a measured substrate. Candidate with the question named (the step from
  "mephenytoin 4-hydroxylase" to CYP2C19 is not in the source). The same sentence lists methsuximide, which is in a
  sibling's scope - noted for the session.
- **methysergide** — nothing. PMID 3709634 (Bredberg 1986, five men): first-pass metabolism to methylergometrine, no
  enzyme. All other hits use it as a serotonin-receptor tool.
- **pergolide** — nothing for its own clearance. PMID 9321526 (Wynalda 1997) measures its inhibition of CYP2D6 and
  CYP3A4 (its effect on those enzymes, not its clearance); reviews (PMID 23565891, 16982285, 18691132) name a family
  CYP3A-mediated interaction potential for ergot dopamine agonists, no member for pergolide's own clearance. No edge.
- **procyclidine** — nothing (no human member). Human pharmacokinetics (PMID 3987788); the metabolism work
  (PMID 7173276, 6532804, 3660855, 6745301) is all **rat**.
- **secobarbital** — nothing (no human member). The label names a family ("hepatic microsomal enzyme system"). The
  literature names the **rat** CYP2B1 it inactivates (PMID 8728507, 8824218, 2913483) and human urinary metabolite
  structures (PMID 239135); putting human CYP2B6 on an edge from the rat enzyme would be a gene by analogy, barred.
- **thiopental** — nothing (no human member). PMID 42855170 (2026) is **rat** (CYP2B1, CYP2C11). Two reviews say in
  terms that the human enzymes are not known: PMID 19442086 "The enzymes involved in the metabolism of thiopental and
  etomidate remains to be elucidated"; PMID 41437621 "no studies have yet identified specific genetic polymorphisms
  influencing its action".

## 2. dothiepin: two candidate rows, ready for a later Fable pass to write

The agency documents (predecessor's log, step 3: HPRA Prothiaden, Medsafe DOSULEPIN VIATRIS) name routes
("N-demethylation, S-oxidation and glucuronic acid conjugation") and no enzyme. The literature names members, all
human in vitro:

- **dothiepin-UGT2B10** (role contributing). PMID 31839590 (Milani et al., *Drug Metab Dispos* 2020, DOI
  10.1124/dmd.119.089482, PMC11022891; digest `4d7d406e37da0f97.txt`, follow-up `fd7063b49aff7425.txt`): pooled human
  liver microsomes against a UGT2B10 poor-metabolizer donor's; dothiepin among compounds "indicated to be selective
  UGT2B10 substrates" (selective = high fraction metabolized by UGT2B10), confirmed by UGT phenotyping and
  conjugative-versus-oxidative tests. PMID 28803208 (Lu, Xie, Wu, *J Pharm Biomed Anal* 2017): "UGT1A4 and UGT2B10
  were primarily responsible for N-glucuronidation of many tertiary amines, including ... dothiepin ..." (a list of
  sixteen; two enzymes for the list). Two independent human in-vitro papers. No UGT1A4 edge proposed (Milani calls
  dothiepin UGT2B10-selective), recorded beside the row, not settled. Milani's full text was not obtained to read the
  fraction of total clearance that goes by N-glucuronidation: three routes failed on 24 December 2026 - Europe PMC
  `rest/PMC11022891/fullTextXML` answered HTTP 500 four times (a busy service, to retry later, not a refusal); the
  PubMed connector returned the abstract with "PMC sent no full text"; the PMC article page answered a human check
  (refusal, respected); the DOI resolves to a linkinghub.elsevier.com stub whose ScienceDirect target refused the
  reader on 23 December. So the row would rest on abstracts and state no fraction.
- **dothiepin-CYP2C19** (role contributing). PMID 23018445 (Attia et al., *Chem Pharm Bull* 2012, recombinant
  CYP2C19/2D6/3A4): "2C19 could be predominant for metabolic activity on tricyclic antidepressants" (amitriptyline,
  fluphenazine, dothiepin compared). PMID 24492587 (Attia et al. 2014, same group): CYP2C19 wild type "had a high
  metabolic activity for all three drugs" (amitriptyline, imipramine, dothiepin). Both are one group's recombinant
  work, so in effect one source. No fraction of total clearance stated by any of the four dothiepin papers.

A later Fable pass can write both from the saved responses through a spec plus the shared row-building logic (each
quotation checked literally against the saved copy); sweep C stopped before writing them.

## 3. Grouping corrections stated for the session (not applied)

- **tranylcypromine** moves from "a US label was read and is silent on the enzyme" to "a source names a family, not a
  member gene" (MAO named for its own clearance, no member). No edge either way.
- **prochlorperazine** and **ethotoin** stand with candidate attributions pending an owner question (QC1, QC2); no
  grouping change forced.
- **benperidol** stays with no source of any kind on the routes this pass may read: the literature route (the last
  one open for it) returned no enzyme at any level.

## 4. Questions for the owner (new; QC1, QC2; O1 to O12 of the 8 December record and Q1 to Q3 of the resume record are
untouched here)

- **QC1. prochlorperazine and CYP2D6.** One source names CYP2D6 for it (a case report, class statement), one
  genotype study found no effect of CYP2C19/2D6/3A5, and the label is silent. Does this support a `contributing` or
  `minor` CYP2D6 row, or does it stay a family CYP statement with no edge? The pass did not write a row.
- **QC2. ethotoin and the mephenytoin 4-hydroxylase.** PMID 2879902 names an enzyme by activity (not a gene) and
  shows ethotoin as its competitive inhibitor and a possible substrate. Does "mephenytoin 4-hydroxylase" name
  CYP2C19 for an ethotoin edge, given that the gene is not in the source and that substrate status is offered as a
  possibility, not measured? This is close to the family-and-analogy question O11.

## Model record

| Steps | Model | What it did |
|---|---|---|
| C-steps 0 to 4 (24 December 2026) | Fable 5.2 (`claude-fable-5-2`), as the system prompt stated | Every digest part and follow-up search read, and every reading in sections 1 to 3; the follow-up tool `/tmp/sweepc/fu.py` (a thin wrapper of the shared `fetch.py`). A safety classifier stopped one reply mid-way; its findings were rewritten more briefly into the log, not reproduced. |
| after the switch (24 December 2026) | Opus 4.8 (`claude-opus-4-8`), after a system notice changed the model | Clerical only: the stop note in the log, this record as a transcription of what Fable read, and the rows file created with its header alone. No source judged, no row written. |
