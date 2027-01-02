# What Zanger and Schwab 2013 says about the enzymes of the 47 medications with no sourced clearing enzyme

Research pass of 2 January 2027, on Fable 5.2 (claude-fable-5-2) throughout. Repository at commit `d73e9d77` on
`main`. The pass wrote this report and its log (`zanger_schwab_review_2027-01-02.progress.md`, which holds every
quotation and is the fuller record) and nothing else: no code, config, CSV or decision row was edited, and nothing
was committed.

**Source.** Zanger UM, Schwab M. Cytochrome P450 enzymes in drug metabolism: regulation of gene expression, enzyme
activities, and impact of genetic variation. Pharmacol Ther 2013;138(1):103-141. PMID 23333322, DOI
10.1016/j.pharmthera.2012.12.007. Read from the owner's copy,
`data/raw/owner_supplied/2026-12-29/Zanger_Schwab_2013_PharmacolTher_CYP_review.pdf` (39 pages, SHA-256
`afae1987acf1dfb9ad33b897fbd155ee8131219410b54fd010e92e37e95dc2da`), with `pdfplumber` 0.11.10 under `python3 -I`.
The file was not copied, changed or committed; nothing was fetched. Journal page = PDF page + 102. The licence of
the article was not looked at by this pass.

**The question.** For each of the 47 medications of section 9.2 of
`docs/records/2026-12/clearing_enzyme_coverage_2026-12-08.md` that the review names: the enzymes it says metabolise
it, any share or rank, the wording, and the work cited. This closes item 6 of that record's section 12.2 as far as
reading the review goes.

## 1. Summary

- **The review names 4 of the 47**: moclobemide, disulfiram, tranylcypromine and oxcarbazepine. All four are among
  the 18 the AGNP guideline already names. **It names none of the 29 the AGNP guideline left unnamed**, so for those
  this route is closed and changes nothing.
- **One gains a gene: moclobemide, CYP2C19**, the gene AGNP already gives in bold. The review reaches it through a
  different primary study (Yu et al. 2001) from AGNP's (Gram et al. 1995), so the two secondary sources do not rest
  on the same work.
- **One is named with a gene that should be held: disulfiram, CYP2A6.** The review says CYP2A6 "contributes to the
  metabolism of" it, citing another review; it does not say whether the parent or a metabolite is the substrate.
- **Two are named only as acting on an enzyme**: tranylcypromine (inhibitor of CYP2A6 and CYP2J2) and oxcarbazepine
  (inducer of CYP3A4/5). No gene.
- **Fractions under decision 9.207: none.** No share of dose, no share of metabolism in vitro and no fold change of
  exposure for any of the four.
- **Contradictions with a row as it stands: none.** All four rows hold no gene.
- **None of the 47 appears in the Substrates/pathways column of the review's Table 3**, its list of 248 pathways.
  The review's compound lists are of well-characterised CYP substrates; the 47 are not among them.
- **The review is a secondary source** and reports no data of its own on any of the four.

## 2. The four, one by one

| Medication | Where (PDF p / journal p) | What the review says | Kind of statement | Work cited | Gene proposed |
|---|---|---|---|---|---|
| moclobemide | Table 1, 5 / 107; text, 21 / 123 | lower clearance with the CYP2C19 null allele; pharmacokinetic effect of CYP2C19 genotype | in-vivo genotype effect, direction only, no figure | Yu et al. 2001, Clin Pharmacol Ther 69:266-273 | CYP2C19 |
| disulfiram | text, 16 / 118; Table 3, 10 / 112 and 13 / 115 | CYP2A6 "contributes to the metabolism"; inhibitor of CYP1A2 and CYP2E1 | unranked, no figure; step (parent or metabolite) not stated | Di et al. 2009, Curr Drug Metab 10:754-800 (a review) | CYP2A6: hold |
| tranylcypromine | Table 3, 10 / 112 and 13 / 115 | inhibitor of CYP2A6 and of CYP2J2 | not clearance | none per cell | none |
| oxcarbazepine | Table 3, 13 / 115 | inducer of CYP3A4/5 | not clearance | none per cell | none |

The sentences, word for word:

- **Moclobemide**, Table 1, row CYP2C19*2, column "Clinical correlations": "↓ clearance & ↑ risk of ADRs for
  antidepressants (amitriptypine, citalopram, clomipramine, moclobemide), antimalarials (proguanil), antifungals
  (voriconazole)" (the review's spelling; the whole cell is in the log). Text, p. 21 / 123: "Pharmacokinetic effects
  associated with CYP2C19 genotype have also been reported for several antidepressants, including clomipramine
  (Nielsen et al., 1994), citalopram (Tai et al., 2002), amitriptyline (Steimer et al., 2005), moclobemide (Yu et al.,
  2001), as well as for benzodiazepines like diazepam (Bertilsson et al., 1989) and clobazam (Kosaki et al., 2004)."
  The review says nothing on CYP2D6 for it, so it does not bear on the tension the AGNP record notes there.
- **Disulfiram**, p. 16 / 118: "Furthermore, CYP2A6 contributes to the metabolism of a number of clinically used
  drugs such as disulfiram, fadrozole, halothane, osigamone, methoxyflurane, pilocarpine, promazine, and valproic
  acid (Di et al., 2009)." Held because decision 9.97 wants the gene named for the step, and the only primary work
  any source has named for disulfiram's CYPs (Madan et al. 1998, through AGNP) concerns a metabolite. Of AGNP's five,
  the review names only CYP2A6 as metabolising it.
- **Tranylcypromine** and **oxcarbazepine**: single-word entries in Table 3's Inhibitors and Inducers columns; the
  lines and the column positions are in the log.

## 3. The 43 not named

Zero occurrences on all 39 pages, by two searches (whole page, then each prose column apart, hyphenation joined and
spaces removed), by stem and synonym: the 29 AGNP left unnamed (articaine, etomidate, naratriptan, oxymorphone,
pyridostigmine, remifentanil, lasmiditan, scopolamine, benztropine, butorphanol, droperidol, dyclonine,
isocarboxazid, mepivacaine, meprobamate, methohexital, molindone, neostigmine, pentazocine, procaine,
prochlorperazine, thiothixene, trihexyphenidyl, betahistine, ethotoin, methysergide, procyclidine, secobarbital and
thiopental) and 14 of AGNP's 18 (hydroxybutyrate, phenelzine, rivastigmine, chlordiazepoxide, fluphenazine,
flurazepam, hydroxyzine, methsuximide, primidone, benperidol, bromazepam, dothiepin, pergolide and sulpiride).

The class word "barbiturates" occurs twice in Table 3, both times in the Inducers column (CYP1A2, "Phenobarbital and
other barbiturates"; CYP2C19, "Barbiturates"). That names a class as inducing an enzyme and gives no enzyme clearing
secobarbital, thiopental or methohexital; no gene follows from it.

## 4. Works a later pass would read (named by the review; none opened here)

- Yu KS, et al. Effect of omeprazole on the pharmacokinetics of moclobemide according to the genetic polymorphism
  of CYP2C19. Clin Pharmacol Ther 2001;69:266-273. A primary in-vivo study; it may give a fold change of exposure by
  genotype, which the review does not.
- Di YM, et al. Structure, function, regulation and polymorphism of human cytochrome P450 2A6. Curr Drug Metab
  2009;10:754-800. A review; read for the primary work behind disulfiram and CYP2A6, and for which step it is.

## 5. What was not checked

- Figures were not examined; the searches read the PDF's text layer only.
- Whether the Table 3 entries for tranylcypromine are in bold type (isoenzyme-selective by footnote b).
- The two cited works were not opened, as the brief asked; the moclobemide and disulfiram statements are therefore
  as the review gives them.
- The article's licence.
