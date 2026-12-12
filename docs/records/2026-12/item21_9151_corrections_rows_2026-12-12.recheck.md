# Recheck of the fix to the record of pass R9151-ROWS (blocking findings B1 and B2)

**Written 12 December 2026 on Fable 5.2 (`claude-fable-5-2`).** A research check. It reads
`item21_9151_corrections_rows_2026-12-12.md` and its rows file `item21_9151_corrections_rows_2026-12-12_rows.csv` as
the fix pass left them (log: `item21_9151_corrections_rows_2026-12-12.fix.progress.md`) against the two blocking
findings of `item21_9151_corrections_rows_2026-12-12.check.md`. It edits nothing; its own log is
`item21_9151_corrections_rows_2026-12-12.recheck.progress.md`.

**Result. Both blocking findings are met by the record as it now stands. Nothing is still blocking.** The fix pass
answered nothing instead of fixing it, so there is no answer of the fix log to weigh; its two departures from the
check's wording both hold on the sources. Four non-blocking points are listed in section 3.

**Which model the reading is from.** Human-GEM v2.1.1, the held copy at
`data/raw/_held_copies_2026-12-04/Human-GEM_worktree_copy/model/` (yml sha256 `daee00ca...a904`, recomputed), read 12
December 2026. **No graph was built**; nothing here is a statement about a built graph.

## 1. B1: the second statement of the carrier in the pinned model. Met.

What the finding asked for, and where it now is:

| asked for | where | holds |
|---|---|---|
| a paragraph giving the two reactions | section 4.1, with a sentence in the summary and a bullet in section 7 | yes |
| a clause on rows 2 and 3 | the OPEN clause of each row's `note` (MAR04691 on row 2, MAR08889 on row 3) | yes |
| a question to the owner, each twin its own decision | section 9, question 5, two sub-questions, no recommendation | yes |

Checked against the pinned yml, read again by this pass:

- MAR08889 (line 210458): `MAM01393e + 2 MAM02519e -> MAM01393c + 2 MAM02519c`, bounds 0 and 1000, rule
  `ENSG00000111181`, rxnFrom HMRdatabase, name "transport of betaine (cytosol to extracellular)".
- MAR04691 (line 142237): `MAM00970e + 2 MAM02519e -> MAM00970c + 2 MAM02519c`, bounds 0 and 1000, rule
  `ENSG00000010379 or ENSG00000111181 or ENSG00000132164 or ENSG00000157103`, HMRdatabase; the model's `genes.tsv`
  gives SLC6A13, SLC6A12, SLC6A11 and SLC6A1 for those four, in that order.
- Every cell of section 4.1's table agrees with these, and so do the two OPEN clauses on the rows.
- Neither id is on `humangem-v211-ready:configs/human_gem_corrections.csv` (branch at `68ef14da`; searched: no line).
- The earlier lines 4.1 cites are there: line 514 of `answers_item21_sheet_10_to_23_2026-12-08.md` ("the step is
  carried at 3 Na+ : 2 Cl- : 1"), line 587 ("SLC6A12 among its genes"), and line 1759 of
  `item21_9151_transmitter_calcium_changes_2026-12-08.md` (the merge by pull request 1177).
- I also listed every reaction of the pinned yml whose rule holds ENSG00000111181: MAR04691, MAR08889, MAR09873,
  MAR09886 and MAR09602. So for betaine and GABA the two reactions of 4.1 are the whole of the second statement.
  MAR09602 is another substrate (section 3, point 3).

The record no longer gives the picture that the accepted answer is delivered by the three rows: the summary says "they
do not by themselves leave SLC6A12 at one ratio", and 4.1 says what is and is not affected. It proposes nothing for
either reaction and says that taking SLC6A12 off MAR04691's rule would be a gene-rule row needing its own sources, as
the finding asked. No equation, pinned value, corrected value or ruling cell changed (rows file compared cell by cell
with the fix pass's before-copy: row 1 identical; row 2 differs in `source_1` and `note`; row 3 in `source_1`,
`source_2` and `note`).

## 2. B2: the wrong statement about betaine's sources, and row 3's two sources. Met.

According to PubMed (the six abstracts and Matskevitch 1999 read again through the connector by this pass, 12 December
2026), every quotation the fix added is in the abstract as returned, word for word:

- López-Corcuera et al. 1992, PMID 1517200 (the PubMed record holds no DOI): the clone "is highly homologous to the
  betaine transporter (BGT1) cloned from canine kidney"; "GAT2 transports betaine with a Km of about 200 microM".
- Forlani et al. 2001, PMID 11336788 ([DOI](https://doi.org/10.1016/s0167-4889(00)00144-0)): "a transport-associated
  current, seen upon addition of betaine or GABA"; "The transport-associated current is strictly dependent on the
  presence of Na(+)." The abstract gives no sign for the current, as the record says.
- Moeckel et al. 1997, PMID 9039055 ([DOI](https://doi.org/10.1152/ajprenal.1997.272.1.F100)): "The removal of Na+
  and Cl- reduced betaine uptake in the outer medullary tubules by 86% and 82%, respectively."
- Völkl and Lang 2001, PMID 11374061 ([DOI](https://doi.org/10.1007/s004240000503)): the transport "is similar to the
  transport by BGT in terms of Na+ and Cl- sensitivity but not the apparent affinity for GABA".
- Borden et al. 1995, PMID 7861179 ([DOI](https://doi.org/10.1046/j.1471-4159.1995.64030977.x)): "The transporter
  displays high affinity for GABA (IC50 of 30 microM)"; betaine "displaying an IC50 of approximately 1 mM".
- Ruiz-Tachiquín et al. 2002, PMID 12111824 ([DOI](https://doi.org/10.1002/jnr.10258)): "The uptake of [(3)H]GABA
  was dependent on both extracellular Na(+) and Cl(-) ions"; "[(3)H]GABA uptake was also inhibited by betaine".
- Matskevitch et al. 1999, PMID 10358010 ([DOI](https://doi.org/10.1074/jbc.274.24.16709)): the four quotations on
  the rows, and the author list (Kwon HM, Handler JS and Lang F among eleven; University of Tübingen).

None of the six abstracts gives a coupling ratio. What the finding asked for, and where it now is:

| asked for | where | holds |
|---|---|---|
| the pass reads the six abstracts | section 4, six bullets; saved file sha256 `b9266447...64d5` (recomputed) | yes |
| "coupling ratio" where the sentences said "measurement" | section 4 (Rasola bullet, betaine bullet), row 2 `source_1`, row 3 `source_1` and `note` | yes, except two sentences outside section 4 (section 3, point 1) |
| "none on the human protein" not claimed | section 4 ("it is not shown that there is none"), row 3 `source_1` ("the searches made ... do not show that there is none"), section 12 (85 records, 8 read, 77 not) | yes |
| row 3's transport and direction rest on betaine itself | row 3 `source_2` opens with López-Corcuera 1992 and Forlani 2001; the ratio is kept apart as one measurement and an inference | yes |
| the wrong sentences withdrawn | section 13 lists them; section 4 says the first draft "was wrong" and why | yes |

**The fix pass's two departures from the check's wording hold.**

- *Moeckel 1997 and Völkl and Lang 2001 not counted as further laboratories.* H. M. Kwon is an author of Moeckel 1997
  and of Matskevitch 1999, and F. Lang of Völkl and Lang 2001 and of Matskevitch 1999 (author lists as PubMed returned
  them). Völkl and Lang's own conclusion says the transport differs from BGT's in apparent affinity for GABA, and
  Moeckel's abstract writes "transporter(s)", so neither shows the carrier measured is BGT1. Not counting them is the
  stricter reading and is right.
- *López-Corcuera 1992 and Forlani 2001 counted.* They share no author with Matskevitch 1999 (Nutley; Varese). That
  the 1992 clone named GAT2 is the mouse BGT1 rests on Kempson 2014's sentence, which is in the saved full text (sha256
  `ebce2232...d0da`) as quoted; Borden 1995's abstract agrees, writing of "mouse and dog BGT-1". So row 3's transport
  has two sources on betaine besides Matskevitch 1999, and the manual-curation rule is met without the inference from
  GABA. Forlani's is a current and not a tracer flux, with no sign in the abstract; the record says so, and the rule
  is met by Matskevitch 1999 and López-Corcuera 1992 alone if Forlani is set aside.

**The statement about the human protein.** One search of my own, through the PubMed connector on 12 December 2026:
`(BGT1 OR "BGT-1" OR SLC6A12) AND human AND ("betaine uptake" OR "betaine transport" OR "[14C]betaine" OR
"[3H]betaine")`, 4 records, all four abstracts read. None reports betaine uptake measured on the human protein. So the
record's sentence stands as it is bounded. One lead, not relied on: Schweikhard et al. 2015, PMID 26348906
([DOI](https://doi.org/10.1042/BJ20131031)), PMC5070602, measured "uptake of radiolabelled substrate into MDCK
(Madin-Darby canine kidney) and HEK293 (human embryonic kidney) cells"; its abstract names neither the species of the
clone nor the substrate.

## 3. Not blocking

1. **Two sentences outside section 4 still say "measurement" where "coupling ratio" is exact.** Section 6.1 (line
   358): Rasola 1995 is "the one measurement on the human protein". Section 9, question 1 (line 442): "the one human
   measurement (Rasola 1995)". Both are about the ratio and read that way in place, but section 4 now names two other
   measurements on the human protein (Borden 1995 and Ruiz-Tachiquín 2002, of GABA transport), and section 13 lists
   this wording as withdrawn from section 4 and row 2. Question 1 goes to the owner, so it is worth one word:
   "the one coupling ratio measured on the human protein" and "the one human coupling ratio (Rasola 1995)".
2. **"The introduction" of Völkl and Lang 2001** (section 4): the sentence "Cl- may be transported together with Na+
   and organic substrate but it is not an obligatory substrate" is in the opening lines of the abstract; the paper's
   introduction was not read. "The abstract's opening" is exact.
3. **MAR09602, for the owner's picture and not part of B1.** The pinned yml holds a fifth reaction on SLC6A12 alone:
   "transport of beta-alanine and chloride (cytosol to extracellular)", `MAM01383e + 2 MAM01442e + 3 MAM02519e ->`
   the cytosolic species, bounds 0 and 1000, HMRdatabase. It is another substrate at the accepted 3 Na+ : 2 Cl- ratio
   and already one-way inward, so it is not a second ratio for betaine or GABA. Matskevitch 1999's abstract lists
   beta-alanine among the compounds inducing current on the dog protein, and López-Corcuera 1992's says "no
   significant transport of beta-alanine could be detected" on the mouse clone; no source was read on it here. It
   could be named in 4.1 so that the list of what the pinned model writes for this gene is whole.
4. **Still owed, as the fix log and section 11 already say:** a mechanical word-for-word round on the new quotations
   (the fix pass's saved file is its own copy of the connector's answers; I compared them by eye against a fresh
   answer and did not save mine); the cobra-path dry run on the edited rows file (only the SBML path was re-run);
   licence findings and bibliography entries for the six works (Opus work); and the substance check's N1 to N10 and
   the mechanical check's six points, which the fix did not take up and which stand as written.

## 4. Reading notes

- PubMed connector, 12 December 2026: `get_article_metadata` for PMIDs 1517200, 11336788, 9039055, 11374061, 7861179,
  12111824, 10358010, and for 15452713, 24429813, 26348906, 10400634; one search (above). Abstracts only; no full
  text was read. The answers were not saved as files by this pass.
- Read from disk: the pinned yml and `genes.tsv`, the saved Kempson 2014 full text, the fix pass's before-copy of the
  rows file, and `git show` of the corrections table on `humangem-v211-ready`.
- No request was refused, no permission request was made or left unanswered, and nothing read carried text addressed
  to an AI assistant.
- This file and its log do not use the word CLAUDE.md asks replies and briefs to avoid.
