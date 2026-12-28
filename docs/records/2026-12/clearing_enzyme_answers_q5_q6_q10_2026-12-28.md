# Answers to three clearing-enzyme questions put to Fable: QB2, QB3/QC2, QC1 (28 December 2026)

**Class: record.** This pass answers the three questions the sweep passes of 23-24 December 2026 left for Fable,
in the order the brief set: QB2 (isocarboxazid), QB3 and QC2 (ethotoin and methsuximide), QC1 (prochlorperazine
and CYP2D6). It **recommends; it does not rule.** Every answer is the owner's to settle. The questions and sources
are in `clearing_enzyme_coverage_resume_2026-12-23_sweeps_index.md`, `_sweep_b.md` and `_sweep_c.md`; the saved
copies are in `data/raw/public_pages/fable_2026-12-23_p5resume/` (and, for the one Opus reading, in
`fable_2026-12-28_answers/`).

## Model note (read first)

The pass began on **Fable 5.2** (the model its system prompt named at the start). All three questions had their
turning quotations gathered and checked against the saved copies while on Fable. **The model then fell back to
Opus 4.8** during the isocarboxazid follow-up search, so the pass stopped, as CLAUDE.md "Models" requires. One
reading (the Laizure 2013 review, under QB2 below) happened after the fallback and is flagged there as
**read on Opus, pending a Fable recheck before it is relied on**; nothing in the other two answers rests on
post-fallback reading.

## The cross-cutting question: is a competing substrate of a measured activity evidence that the same enzyme clears it?

This reasoning reaches several rows (methsuximide, ethotoin, and any future row resting on an inhibition or
competing-substrate experiment), so it is set out on its own, as the brief asked.

A competing-substrate or competitive-inhibition experiment shows that the compound **binds** the enzyme's active
site well enough to slow the enzyme's action on its marker substrate. It does **not** show that the enzyme
**turns the compound over** (clears it): a tight-binding inhibitor that is never metabolised produces the same
result. The authors of PMID 2879902 say so themselves: competitive inhibition near the marker's Km "**may
indicate** that the isozyme is involved in the metabolism of the substrates under consideration" (saved
`a48358a1bef4ce23.txt` / `0094b52e46a57873.txt`) - their own word is "may", and substrate status is offered as
a hypothesis, not measured.

**Recommendation.** A competing-substrate / competitive-inhibition finding, on its own, is **not** sufficient
evidence that the enzyme clears the compound, and should not by itself create a `clears` edge. It is evidence the
compound binds the enzyme, which is weaker than the label-based rows the committed table is built from (which
rest on a source naming the enzyme as metabolising the medication). This is a general rule the repository has
not settled; the owner may wish to register it, since it governs QB3 and QC2 and any similar row.

## QB2. Isocarboxazid: does it take no clearing edge, or is there a route to a gene that does not rest on inference?

**Recommended answer: there is now a candidate route to a gene (CES1) that does not rest on the pass's own
inference - but it must be confirmed on Fable before use, and until then isocarboxazid takes no edge.**

What `_sweep_b` had (all on Fable, quotations checked in the saved copies):
- PMID 8654188 (Hosokawa et al., Drug Metab Dispos 1995; saved `0d555c6c7cfc1362.txt`): in 12 human livers the
  hydrolysis is attributed to "one major carboxylesterase isozyme that is immunoreactive with anti-RH1 in human
  liver microsomes", anti-RH1 being an antibody raised against a **rat** isozyme. The abstract names **no human
  gene**. Writing CES1 from this alone would be the pass's inference (barred by decision 9.97, no gene by
  analogy). The earlier rat-liver line (PMIDs 6178187, 2609020, etc.) is all rat and names a family and rat
  isozymes only.

The new material (**read on Opus 4.8 after the fallback; flagged, pending a Fable recheck**):
- PMID 23386599 (Laizure et al., Pharmacotherapy 2013, PMC4572478, DOI 10.1002/phar.1194; saved search
  `fable_2026-12-28_answers/5d29d986b730a5b4.txt`, full text via the PubMed connector), a review of human
  carboxylesterases, names isocarboxazid as an **hCE1** substrate in so many words: "The hydrolysis of the
  **hCE1** substrates p-nitrophenyl acetate, clofibrate, and **isocarboxazid** demonstrated a six- to
  thirty-fold variability in human liver microsomes". hCE1 is the human gene **CES1**. This is a source naming a
  **human** enzyme (by its standard human name, not by analogy to the rat isozyme) for this medication, which is
  exactly what QB2 asked whether exists. Laizure cites the same human-liver work (its reference 32) for the
  statement.

**The strongest case against an edge:** (1) the Laizure naming was read on the fallback model and is unconfirmed;
by CLAUDE.md it cannot be relied on until a Fable pass reads it. (2) Even once confirmed, it is a review's
statement, not a primary measurement of isocarboxazid turnover by recombinant CES1; it rests on the same
human-liver microsome work (anti-RH1) that names no gene primarily - the review supplies the gene identity.
Under "manual curation takes more than one source", a second independent naming of CES1 for isocarboxazid would
strengthen it. (3) isocarboxazid is a MAO inhibitor whose own target is MAO; the clearing enzyme here (a
carboxylesterase) is not its target, so no self-edge concern arises.

**What would settle it:** a Fable pass confirming the Laizure quotation, and ideally a second source naming CES1
(or hCE1) for isocarboxazid - for example the primary paper Laizure cites (reference 32), or a recombinant-CES1
turnover measurement. If the owner accepts a review's explicit human-gene naming as "a source names the gene for
this step" (not analogy), isocarboxazid earns a CES1 `contributing` edge once confirmed. If the owner requires a
primary measurement of turnover, it stays a family-level finding with no edge pending that.

**This is partly the owner's to decide:** whether a review that names the human gene (hCE1 = CES1), citing
human-liver work, counts as a source naming the gene for the medication under decision 9.97, or whether only a
primary turnover measurement does.

## QB3 and QC2. Ethotoin and methsuximide: does either earn a CYP2C19 edge, and does the answer differ between them?

**Recommended answer: neither earns a CYP2C19 edge on the evidence read, and the answer does not differ between
them - both rest on the same competing-substrate reasoning, which (per the cross-cutting section) is not
sufficient for a `clears` edge.**

The evidence (Fable, quotations checked):
- **methsuximide.** PMID 7640152 (Wright et al., Br J Clin Pharmacol 1995; saved `a432763a1edd7fdf.txt`) calls it
  one of "the CYP2C19 substrates" - but only while **using** it as a competing substrate to inhibit proguanil
  metabolism ("The effects of the CYP2C19 substrates, mephenytoin, methsuximide and mephobarbitone on the
  metabolism of proguanil ... were studied"). It names the gene but does not measure methsuximide's own turnover.
  PMID 2879902 (Hall et al., J Pharmacol Exp Ther 1987; saved `a48358a1bef4ce23.txt`) shows methsuximide as a
  competitive inhibitor of the mephenytoin 4-hydroxylase (named by activity, no gene in the abstract), with the
  "may indicate" hypothesis quoted above.
- **ethotoin.** PMID 2879902's same sentence lists ethotoin: "Competitive inhibition of 4-hydroxylation was
  observed with ethotoin, mephobarbital, methsuximide and phensuximide" (saved `0094b52e46a57873.txt`). No source
  read measures ethotoin's own turnover; the enzyme is named only by activity ("mephenytoin 4-hydroxylase"), not
  by gene, in the source. The ethotoin label names metabolites and no enzyme.

**The difference between the two, and why it does not change the answer.** methsuximide has one source (PMID
7640152) that writes the gene "CYP2C19"; ethotoin has only the activity name "mephenytoin 4-hydroxylase" and no
source writing the gene. So ethotoin carries the extra burden of the activity-to-gene step (the same step
question O11/O12 raises). But **both** fail at the prior hurdle: in every source read, each appears as a
*competing substrate / competitive inhibitor* of the activity, never as a compound whose clearance by the enzyme
was measured. Since binding is not clearance (cross-cutting section), neither earns an edge, and the gap in
ethotoin's gene naming is moot.

**Strongest case for an edge (against the recommendation):** CYP2C19 is well known clinically to 4-hydroxylate
these hydantoin/succinimide anticonvulsants, and "mephenytoin 4-hydroxylase" is the historical name for CYP2C19,
so a reader could treat the naming as settled. But the repository's standard is a source that states the enzyme
*metabolises the medication*, measured; the sources read state binding and offer metabolism as a hypothesis
("may indicate").

**What would settle it:** a primary source measuring turnover of methsuximide (or ethotoin) by CYP2C19 -
recombinant CYP2C19 kinetics, a CYP2C19 poor-metaboliser pharmacokinetic study, or a label naming CYP2C19 as
clearing it. Note the full texts of PMID 7640152 and PMID 2879902 were read as abstracts only; a Fable full-text
read might find a turnover measurement the abstracts omit, and is worth doing before the owner rules.

## QC1. Prochlorperazine and CYP2D6: edge or no edge?

**Recommended answer: no CYP2D6 edge on the evidence read.**

The evidence (Fable, quotations checked in `f2352de3a5760582.txt`):
- The label is silent (prior passes).
- PMID 34407866 (Wong and Fogel, J Med Case Rep 2021, a case report, PMC8375217, record licence field "cc by"):
  a **class statement** in passing - the three medications are "drugs all metabolized by the cytochrome P450 2D6
  (CYP2D6) enzyme" - and its own conclusion concedes "The metabolism of ondansetron, metoclopramide, or
  prochlorperazine in patients with the *41 CYP2D6 allele **has not been studied**."
- PMID 28853295 (Tashiro et al., Ann Clin Biochem 2018, 48 patients): prochlorperazine is "largely metabolized
  ... by cytochrome P450s (CYPs)" (family), and "The CYP genotypes **did not affect** the plasma concentrations
  of prochlorperazine and its metabolites" (genotypes of CYP2C19, CYP2D6, CYP3A5).

**Weighing them.** The one source naming CYP2D6 is an unsupported class assertion in a case report, which itself
says the relevant metabolism "has not been studied"; the one source that actually measured genotype effect found
**no effect** of CYP2D6 (or CYP2C19 or CYP3A5) on prochlorperazine levels. The direct genotype evidence outweighs
the passing class statement. A `contributing` CYP2D6 edge is not supported; the sourced position is a
family-level "CYPs" statement with no member earning an edge.

**Strongest case for an edge:** phenothiazines as a class are commonly CYP2D6 substrates, and the case report ties
a CYP2D6 *41 allele to dystonic reactions in one family - clinically suggestive. But a single case report's class
statement, contradicted by the one genotype study, is thin, and the case report does not measure prochlorperazine
metabolism.

**What would settle it:** a primary study measuring prochlorperazine clearance against CYP2D6 genotype or under a
CYP2D6 inhibitor (the Tashiro study is the nearest and is negative), or a label naming CYP2D6. PMID 16291713
(Finn et al. 2005) names metabolites and no enzyme and its full text is unread; a Fable full-text read could
check it, but it is unlikely to name CYP2D6.

## Summary of recommendations (the owner rules)

- **QB2 isocarboxazid:** a candidate CES1 edge now has a route that is not the pass's inference - PMID 23386599
  names isocarboxazid an hCE1 (CES1) substrate - **but that reading was on the Opus fallback and must be
  confirmed on Fable first**; until then, no edge. Owner to decide whether a review's explicit human-gene naming
  satisfies decision 9.97 or whether a primary turnover measurement is required.
- **QB3/QC2 methsuximide and ethotoin:** no CYP2C19 edge on the evidence read; both rest only on
  competing-substrate / competitive-inhibition data, which is binding not clearance. The answer does not differ
  between them (ethotoin additionally lacks any gene-level naming). A Fable full-text read of PMID 7640152 and
  2879902 is advisable before the owner rules.
- **QC1 prochlorperazine-CYP2D6:** no edge; a case-report class statement (which concedes the metabolism "has not
  been studied") is outweighed by a genotype study that found no effect.
- **Cross-cutting:** recommend the owner register that a competing-substrate / competitive-inhibition finding
  alone does not create a `clears` edge (binding is not clearance), since it governs QB3, QC2 and any similar row.
