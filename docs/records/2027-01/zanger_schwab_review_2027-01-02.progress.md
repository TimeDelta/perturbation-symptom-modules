# Progress log: what Zanger and Schwab 2013 says about the enzymes of the 47 medications of section 9.2

Research pass of 2 January 2027, model Fable 5.2 (claude-fable-5-2). Repository at commit `d73e9d77` on `main`.
Report: `zanger_schwab_review_2027-01-02.md` beside this log. This log is the primary deliverable; a successor can
continue from it alone. Nothing is committed, and no code, config, CSV or decision row is edited.

**Source.** Zanger UM, Schwab M. Cytochrome P450 enzymes in drug metabolism: regulation of gene expression, enzyme
activities, and impact of genetic variation. Pharmacol Ther 2013;138(1):103-141. PMID 23333322, DOI
10.1016/j.pharmthera.2012.12.007. Owner's copy (never commit, never delete):
`data/raw/owner_supplied/2026-12-29/Zanger_Schwab_2013_PharmacolTher_CYP_review.pdf`, 39 pages, SHA-256
`afae1987acf1dfb9ad33b897fbd155ee8131219410b54fd010e92e37e95dc2da`. Read with `pdfplumber` 0.11.10 under
`python3 -I`. Journal page = PDF page + 102.

## Step 0 (read first): the list and the AGNP record

- Read section 9.2 of `docs/records/2026-12/clearing_enzyme_coverage_2026-12-08.md` (the 47) and sections 1, 3 and 5
  of `docs/records/2026-12/agnp_guideline_enzymes_2026-12-29.md` (18 named by AGNP, 29 not).

## Step 1: whole-PDF search for all 47, by name stem and synonym

Searched the extracted text of all 39 pages, line breaks and hyphenation joined, case-insensitive, for a stem of each
of the 47 and the synonyms oxybate, GHB, hyoscine, benzatropine, tiotixene, dosulepin, suximide, benzhexol,
quinalbarbitone, and the class words "triptan" and "barbit".

**Only four of the 47 are found anywhere in the review**: moclobemide (PDF pp. 5, 21, 39), disulfiram (pp. 10, 13,
16), tranylcypromine (pp. 10, 13), oxcarbazepine (p. 13). All four are among the 18 AGNP names. **None of the 29 AGNP
left unnamed is in the review**: articaine, etomidate, naratriptan (and no "triptan" at all), oxymorphone,
pyridostigmine, remifentanil, lasmiditan, scopolamine, benztropine, butorphanol, droperidol, dyclonine, isocarboxazid,
mepivacaine, meprobamate, methohexital, molindone, neostigmine, pentazocine, procaine, prochlorperazine, thiothixene,
trihexyphenidyl, betahistine, ethotoin, methysergide, procyclidine, secobarbital and thiopental each gave zero hits.
Of the other 14 of the AGNP 18, zero hits too: hydroxybutyrate (the two "GHB"/"hydroxybut" matches on pp. 27 and 31
are false, inside "troughbloodlevels"), phenelzine, rivastigmine, chlordiazepoxide, fluphenazine, flurazepam,
hydroxyzine, methsuximide, primidone, benperidol, bromazepam, dothiepin, pergolide, sulpiride (searched in step 2).
The class phrase "Phenobarbital and other barbiturates" occurs on p. 10; to be placed in step 2 (which column).

Next: read the context of each of the four hits and settle which column of Table 3 each sits in (substrate,
inhibitor or inducer), with the words' x positions; check sulpiride; then moclobemide, disulfiram, tranylcypromine,
oxcarbazepine in turn.

## Step 2: second search, column by column, and the layout of the tables

- The first search ran on whole-page text, where the two prose columns interleave and a name hyphenated across a
  line could be missed. Repeated on each prose column cropped apart (tables pages whole), hyphenation joined and all
  spaces removed, for the same stems plus "sulpir". **Same result: only moclobemide (PDF pp. 5, 21, 39), disulfiram
  (pp. 10, 13, 16), tranylcypromine (pp. 10, 13) and oxcarbazepine (p. 13).** Sulpiride: zero.
- Table 3 ("Chemical interaction profiles of human hepatic drug metabolizing cytochromes P450.", PDF pp. 10-14 /
  journal pp. 112-116) has columns "CYP isoform, substrate structural characteristics", "Substrates/pathways",
  "Inhibitors" and "Inducers". Column x positions on the landscape pages: substrates 234, inhibitors 494, inducers
  606. Footnotes (PDF p. 14), word for word: "a Substrates/pathways are grouped by the major metabolizing P450 enzyme
  in liver with other contributing enzymes given in parentheses. Drugs selectively metabolized by one form and used
  for phenotyping are printed in bold-type. Endogenous substrates are underlined." / "b Inhibitors listed have shown
  to inhibit the respective P450 significantly in vivo or in human liver microsomes; isoenzyme-selective inhibitors
  are shown in bold-type." / "c Inducers that have been shown to induce the respective P450 significantly in vivo or
  in human hepatocytes; isoenzyme-selective inducers are shown in bold-type." Table 3 cites no work per cell and
  gives no share or figure for any pathway: "major" enzyme by block, contributors in parentheses.
- **None of the 47 is in the Substrates/pathways column of Table 3.** The Table 3 hits are all in the other columns
  (below). Class entries, not a medication of the 47 and not clearance: "Phenobarbital and other barbiturates"
  (inducers of CYP1A2, p. 10) and "Barbiturates" (inducers, top of p. 12, the CYP2C19 block continued from p. 11).
  These say a barbiturate induces an enzyme; they name no enzyme clearing secobarbital, thiopental or methohexital.

## Medication 1: moclobemide (AGNP names it: CYP2C19 bold, CYP2D6)

- Table 1 ("Selected genetic polymorphisms of human cytochromes P450 and POR."), PDF p. 5 / journal p. 107, row
  CYP2C19*2 (functional effect "Null allele"), column "Clinical correlations", cell word for word: "↓ Clearance &
  ↑ efficacy of PPIs in Helicobacter pylori eradication therapy; ↓ anticoagulation effect of clopidogrel & ↑
  cardiovascular events; ↓ clearance & ↑ risk of ADRs for antidepressants (amitriptypine, citalopram, clomipramine,
  moclobemide), antimalarials (proguanil), antifungals (voriconazole)" ("amitriptypine" is the review's spelling;
  the last word "(voriconazole)" is printed on the line of the CYP2C19*3 row, the cell running on).
- Text, PDF p. 21 / journal p. 123, left column, section on CYP2C19: "Pharmacokinetic effects associated with
  CYP2C19 genotype have also been reported for several antidepressants, including clomipramine (Nielsen et al.,
  1994), citalopram (Tai et al., 2002), amitriptyline (Steimer et al., 2005), moclobemide (Yu et al., 2001), as well
  as for benzodiazepines like diazepam (Bertilsson et al., 1989) and clobazam (Kosaki et al., 2004)." (line-break
  hyphen of "clomipra-mine" joined).
- Cited work (reference list, PDF p. 39 / journal p. 141): "Yu, K. S., Yim, D. S., Cho, J. Y., Park, S. S., Park,
  J. Y., Lee, K. H., et al. (2001). Effect of omeprazole on the pharmacokinetics of moclobemide according to the
  genetic polymorphism of CYP2C19. Clin Pharmacol Ther 69, 266–273." Not opened. It is a different primary study
  from the one AGNP cites for its bold CYP2C19 (Gram et al. 1995, AGNP reference 285).
- Own data or cited: cited (secondary). Figure: none. The review gives a direction (lower clearance with a null
  allele) and no share of dose, no in-vitro share and no fold change.
- Not in Table 3 at all. The review says nothing on CYP2D6 for moclobemide, nor on its N-oxidation.
- **Gene I would put on a row: CYP2C19**, named for this medication's clearance (Table 1 cell) and as an in-vivo
  genotype effect on its pharmacokinetics (p. 21). This is a second secondary source agreeing with AGNP, resting on
  a different primary work. No fraction under 9.207. No contradiction: the row is empty ("no source read").
- Next: disulfiram.

## Medication 2: disulfiram (AGNP names it: five CYPs, all on hold as cited for a metabolite)

- Text, PDF p. 16 / journal p. 118, left column, section on CYP2A6: "Furthermore, CYP2A6 contributes to the
  metabolism of a number of clinically used drugs such as disulfiram, fadrozole, halothane, osigamone,
  methoxyflurane, pilocarpine, promazine, and valproic acid (Di et al., 2009)." (line-break hyphen of
  "me-thoxyflurane" joined).
- Cited work (PDF p. 31 / journal p. 133): "Di, Y. M., Chow, V. D. -W., Yang, L. -P., & Zhou, S. -F. (2009).
  Structure, function, regulation and polymorphism of human cytochrome P450 2A6. Curr Drug Metab 10, 754–800." By
  its title that is itself a review, so the statement is third-hand; the primary work is not named here. Not opened.
- Table 3, PDF p. 10 / journal p. 112: "Disulfiram" in the **Inhibitors** column of the CYP1A2 block (line:
  "Clozapine N-demethylation (3A4/5) Disulfiram Carbamazepine"). Table 3, PDF p. 13 / journal p. 115: "Disulfiram"
  in the **Inhibitors** column of the CYP2E1 block (line: "Benzene hydroxylation and hydrochinone formation
  Disulfiram Isoniazid"), with "Diethyldithiocarbamate" the entry above it. Both say the compound inhibits an
  enzyme, not that the enzyme clears it. It is not in any Substrates/pathways cell.
- Own data or cited: cited, through a review. Figure: none ("contributes", no rank, no share).
- **Gene: CYP2A6 named for "the metabolism of" disulfiram; I would hold it, not put it on a row yet.** Reasons:
  (i) the sentence does not say whether the parent compound or its metabolite is the substrate, and the only primary
  work any source has named for these CYPs (Madan et al. 1998, AGNP reference 197) is about the metabolite
  diethyldithiocarbamate methyl ester, so 9.97's step-for-step requirement is not met by this sentence; (ii) the
  chain is review citing review. It does agree with AGNP in listing CYP2A6. The review names none of AGNP's other
  four as metabolising it: CYP1A2 and CYP2E1 appear only as enzymes it inhibits; CYP2B6 and CYP3A4 not at all.
- No contradiction with the row (empty, "label silent").
- Next: tranylcypromine.

## Medication 3: tranylcypromine (AGNP: "MAO, unclear")

- Table 3, PDF p. 10 / journal p. 112: "Tranylcypromine" in the **Inhibitors** column of the CYP2A6 block (line:
  "Letrozole, carbinol formation (3A4/5) Tranylcypromine Rifampicin"). Table 3, PDF p. 13 / journal p. 115:
  "Tranylcypromine" in the **Inhibitors** column of the CYP2J2 block (line: "Danazol hydroxylation Tranylcypromine";
  the block runs from "CYP2J2 Albendazole S-oxidation" to the line before "CYP3A4/5"). Whether either is in bold
  type was not checked (type weight not read).
- The review names no enzyme that metabolises tranylcypromine. **No gene.** The review does not cover monoamine
  oxidase, so it neither supports nor contradicts AGNP's "MAO, unclear". Row empty; no contradiction. This agrees
  with section 9.2's note that the literature on it is "studies of it as an inhibitor".
- Next: oxcarbazepine.

## Medication 4: oxcarbazepine (AGNP: AKR, UGT2B15)

- Table 3, PDF p. 13 / journal p. 115: "Oxcarbazepine" in the **Inducers** column of the CYP3A4/5 block (line:
  "Cyclosporine A hydroxylation (M1 and M17 formation) Oxcarbazepine"; x position 606, the inducers column).
- The review names no enzyme that metabolises it. **No gene.** The review covers CYPs only, so it is silent on the
  reductases and UGT of the label row; no contradiction.

## Step 3: the other 43

- Zero occurrences in the review, by both searches (steps 1 and 2): the 29 AGNP left unnamed (listed in step 1) and
  the 14 others of AGNP's 18 (hydroxybutyrate, phenelzine, rivastigmine, chlordiazepoxide, fluphenazine, flurazepam,
  hydroxyzine, methsuximide, primidone, benperidol, bromazepam, dothiepin, pergolide, sulpiride).
- What the search could miss: a name printed in a figure as an image (the searches read the text layer only; Figs.
  were not examined), or a spelling not among the stems. The stems were 4 to 10 letters, matched without regard to
  case or spacing.

## Result (2 January 2027, on Fable 5.2 throughout; no model change notice was received)

- The review names **4 of the 47** (moclobemide, disulfiram, tranylcypromine, oxcarbazepine), **0 of the 29** AGNP
  did not name.
- Gains a gene: **1** (moclobemide, CYP2C19; already AGNP's). Named but held: 1 (disulfiram, CYP2A6). No gene: 2.
- Fractions: **none of any kind**.
- Contradictions with a row as it stands: **none**.
- Works for a later pass: Yu et al. 2001 (Clin Pharmacol Ther 69:266-273) for moclobemide; Di et al. 2009 (Curr Drug
  Metab 10:754-800), a review, for disulfiram and CYP2A6, to find the primary work it cites.
- Pass complete. Nothing further to do in this source.
