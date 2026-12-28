# Recommended answer to Q4 (rivastigmine and UGT2B7) and the general genotype point; three rechecks owed (28 December 2026)

**Class: record. The pass recommends; it rules nothing. No row is written, no config is touched.** This pass was
asked to do four things in order: (1) answer Q4 (rivastigmine-UGT2B7), which two stopped passes left owed; (2) recheck
the isocarboxazid "hCE1 substrate" reading made on Opus; (3) recheck the recommendation prose of the q7_q8 record;
(4) the same light recheck for the q9_q11 record.

## Model record and status

| Steps | Model | Work |
|---|---|---|
| Model check, predecessors' records read, Q4 sources read and appraised | **Fable 5.2** (`claude-fable-5-2`), as the system prompt stated | Section 1 and section 2 below, formed on Fable: the US label re-read, the two Europe PMC records (PMID 32520597, PMID 23206182) checked in the saved copy |
| Transcribing the Fable-formed Q4 into this record, and this stop note | fell back to **Opus 4.8** (`claude-opus-4-8`) | Clerical only. No source judged after the switch |

**The model fell back from Fable 5.2 to Opus 4.8 immediately after Q4 was appraised and before any of the three
rechecks (steps 2-4) began.** CLAUDE.md, "Models": "A research step whose model falls back from Fable is stopped and
reported, not finished on the fallback model." A recheck of a reading, and of recommendation prose against sources, is
research (interpreting sources for a decision). **So steps 2, 3 and 4 are owed, not done** (section 3); they need a
fresh Fable pass. Every pass in this line has ended at a fallback, so Q4 was taken first, as the brief asked.

The working log is `clearing_enzyme_answers_q4_and_rechecks_2026-12-28.progress.md`. Saved copies are in
`data/raw/public_pages/fable_2026-12-23_p5resume/` (the predecessor passes') and
`data/raw/public_pages/fable_2026-12-28_answers/` (this pass's label read), with address, time and SHA-256 in the log.

## 1. Rivastigmine and UGT2B7 (Q4) — recommended answer: no edge, no gene

**Recommended answer: no UGT2B7 edge and no UGT2B7 gene.** The `clears` row for rivastigmine stays as it is
(`proposed_clears_rows.csv` line 349: "cholinesterases, its own targets", role main, "hydrolysis; CYPs minimally
involved"), under option O11's family-only treatment. No UGT2B7 row.

**The text it turns on.**

- The US label (rivastigmine tartrate, Alembic, openFDA set_id `0044f1d7-613c-4611-8481-13032c8cb390`, effective
  20220321; saved `de7fa0174178583f.txt`): "Rivastigmine is rapidly and extensively metabolized, primarily via
  cholinesterase-mediated hydrolysis to the decarbamylated metabolite." and "Based on evidence from in vitro and
  animal studies, the major cytochrome P450 isozymes are minimally involved in rivastigmine metabolism." For the
  urinary conjugate: "The sulfate conjugate of the decarbamylated metabolite is the major component excreted in urine
  and represents 40% of the dose." The strings "glucuron" and "UGT" do not occur in the label; the one conjugation it
  names is **sulfate**, not glucuronidation.
- The EMA document gives hydrolysis by cholinesterases (recorded in `_sweep_f.md` section 1; not re-read this pass).
- The review, Cacabelos 2020 (PMID 32520597, Expert Opin Drug Metab Toxicol; saved `d1b0ef9d2482fdbf.txt`), in its
  "Expert opinion": "With the exception of Rivastigmine (UGT2B7, BCHE-K), the other AChEIs are primarily metabolized
  via CYP2D6, CYP3A4, and UGT enzymes". A single parenthesis beside the medication.
- The genotype-concentration association study, Sonali et al. 2013 (PMID 23206182, CNS Neurosci Ther; saved
  `d1b0ef9d2482fdbf.txt`), in its conclusion: "Poor metabolizer subjects of UGT2B7 polymorphism in patients under
  rivastigmine combination therapy have higher drug levels with a poor response to the drug treatments." Its result
  paragraph reports allele frequencies and responder/non-responder drug levels; it measures no reaction and reports no
  fraction of clearance.

**Why no edge.**

1. Nothing read phenotypes the reaction. UGT2B7 is named for this medication by a review's parenthesis and by one
   genotype-concentration association study; neither measures UGT2B7 acting on rivastigmine, and neither gives a
   fraction of clearance. A clearing edge is a catalysed reaction, and none is measured here.
2. The glucuronidation route itself is named by no primary source. The US label names cholinesterase hydrolysis as the
   primary route, CYPs as minimal, and — for the conjugate in urine — **sulfate** conjugation, not glucuronidation.
   The EMA document gives hydrolysis. So the route UGT2B7 would perform (glucuronidation) is absent from both
   regulatory documents, which under the uniform-method rule are the first sources for this medication.
3. The association is confounded in the way the general point below describes: it is a steady-state-level and
   clinical-response association measured **under combination therapy**, where co-medication is exactly the kind of
   confound that produces a genotype-concentration association without the enzyme clearing the parent compound.

**The strongest case for an edge (against the recommendation).** UGT2B7 is named for *this medication itself*, not by
analogy, so the no-gene-by-analogy rule (decision 9.97) does not block it; and it is named by two independent sources
of different kinds (a review and a primary association study), which is more than many family-only rows have. One
could argue a candidate/`contributing` UGT2B7 edge, carrying an "unphenotyped; route not in label" note.

**Why the recommendation still holds against that.** Being named for the medication itself clears the no-analogy bar
but does not supply what a clearing edge needs, which is a measured reaction. Both named sources are about plasma
levels and clinical response, not clearance; the one route a label names for a conjugate is sulfate, not
glucuronidation; and the association's combination-therapy setting is a confound, not evidence of catalysis. A
candidate edge would assert glucuronidation as a clearance route that no primary source names.

**What would settle it.** A reaction phenotyping of rivastigmine (or its decarbamylated metabolite) glucuronidation
against recombinant human UGT2B7, or human liver/intestinal microsomes under UGT2B7-selective conditions, reporting
the member enzyme and its contribution. The searches made (saved `d1b0ef9d2482fdbf.txt`, 3 hits; `e5f3ca5ca82ac7d1.txt`,
85 hits) found none.

**Left to the owner.** (a) No edge, the row staying with the cholinesterase family as now, which this pass recommends.
(b) A candidate/`contributing` UGT2B7 edge carrying the "named by one review and one association study; no phenotype;
glucuronidation route not in the label or EMA document" note. The choice is the owner's.

## 2. Is a genotype-concentration association evidence that the enzyme performs the reaction?

**Recommended answer: no, not on its own.** An association between a variant in a metabolizing-enzyme gene and a plasma
concentration (or a clinical response read as a proxy for concentration) is *consistent* with that enzyme clearing the
compound, but it is not evidence that the enzyme performs the reaction, for four reasons that apply generally:

1. **It is a statistical relationship, not a catalysed reaction.** It does not show the enzyme acting on the compound,
   does not identify which reaction, and gives no fraction of clearance — the three things a clearing edge asserts.
2. **Linkage.** A genotyped variant can be in linkage disequilibrium with the true causal variant, which may sit in a
   different gene or pathway; the association then marks a haplotype, not the enzyme named.
3. **Confounding, sharpest under combination therapy.** When the association is measured under co-medication (as in
   PMID 23206182), a co-administered compound that shares or competes for a route, or that is itself affected by the
   genotype, can produce the concentration difference without the named enzyme clearing the index compound.
4. **Direction and pathway ambiguity.** A concentration association can arise through transport, regulation
   (a transcription-factor or nuclear-receptor genotype), or a co-regulated pathway, not only through the catalytic
   step the gene names.

So a pharmacogenetic genotype-concentration (or genotype-response) association supports a **candidate** at most. A
clearing edge should rest on a reaction phenotype — recombinant enzyme, or human microsomes with selective
inhibition or substrate depletion — that measures the enzyme acting on the compound. **This reaches other rows:** any
`clears` candidate whose only enzyme evidence is a genotype-concentration or genotype-response association is a
candidate, not an edge, and is recorded as such until a reaction phenotype is found. This is a recommendation; the
owner rules whether to adopt it as a standing treatment.

## 3. Steps 2, 3 and 4 — owed, not done (model fell back from Fable)

The model fell back from Fable 5.2 to Opus 4.8 before any of the three rechecks began, so none was done; CLAUDE.md,
"Models", stops a research step at the fallback. This pass states no view on them. What a restarted Fable pass must do:

- **Step 2 (isocarboxazid).** Confirm or correct, against the source, that PMID 23386599 (Laizure et al. 2013,
  PMC4572478) names isocarboxazid an "hCE1 substrate" — the reading recorded in
  `clearing_enzyme_answers_q5_q6_q10_2026-12-28.md`, made after that pass fell back to Opus 4.8 and flagged as needing
  Fable confirmation. Europe PMC's fullTextXML answered HTTP 500 there; the PubMed connector's full-text tool is a
  permitted route (CLAUDE.md). Then say whether, confirmed, it answers Q5 on isocarboxazid and with what weight:
  a review naming a human gene (CES1/hCE1) against the primary study (PMID 8654188) that names only an
  antibody-identified isozyme.
- **Step 3 (q7_q8 record).** Recheck the recommendation prose of
  `clearing_enzyme_answers_q7_q8_2026-12-28.md` against the sources that pass read on Fable (which its record names);
  its reading was all on Fable, only the recommendation prose may have been written at the fallback. Say whether each
  recommendation follows from those sources, and correct it in place where it does not, marking the correction as the
  restarted pass's with its date.
- **Step 4 (q9_q11 record).** The same light recheck for `clearing_enzyme_answers_q9_q11_2026-12-28.md`, whose two
  recommendations (disulfiram's direction test, and the common-origin test for two brand names) were composed on Fable
  with the fallback reported at the writing turn's boundary. In particular check the direction claim against the
  sources: that every enzyme named for disulfiram lies on its activation route, so a sign -1 `clears` edge would state
  the opposite of the physiology, while clobazam and tetrabenazine are the opposite shape.
