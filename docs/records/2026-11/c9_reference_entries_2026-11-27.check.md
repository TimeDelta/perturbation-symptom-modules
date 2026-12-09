# Check of reference_entries_proposed.bib (27 November 2026, on Fable)

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). Scratch copy: `measurement_error_pass/reference_entries_check.md`, the
> independent check of `c9_reference_entries_2026-11-27.md` and its proposed entries. Model: Fable (its title);
> finished (log step 7). Its two corrections are applied in the entries on `main` (`7d3819aa`). Its log is filed as
> `c9_reference_entries_2026-11-27.check.progress.md`.

The proposed file was not edited. Sources: PubMed connector `get_article_metadata` (PMIDs 17846135, 11288102); Europe
PMC REST core records fetched afresh with experiments/read_public_page.py, saved as `check_pages/4d57534d03c870c6.txt`
(17846135) and `check_pages/7e836f57bc8719c7.txt` (11288102); the saved PMC page
`paroxetine_carrier_pass/pages/21b4a80830e6e67d.html.txt`; docs/references.bib and
docs/item37_rulings_draft_2026-11-13.md in the repository.

Totals: 54 claims checked; 51 confirmed, 2 corrected, 1 not found.

## 1. Keys and PMIDs against docs/references.bib
grep of docs/references.bib (960 entries) for `vanderlee2007`, `kariv2001`, `17846135`, `11288102`, `PMC2151442`,
`AAC.01243`, `aid-jps1014`, `van der Lee`, `Kariv`: no hit. Both keys are free and neither PMID is present.
`git grep` finds the two PMIDs only in docs/item37_rulings_draft_2026-11-13.md. The `pmcid` and `number` fields are
in use in the file (91 and 783 entries). Braces balance and every percent sign is escaped.

## 2. vanderlee2007interaction: fields (10 of 10 confirmed)
| field | entry | PubMed | Europe PMC |
|---|---|---|---|
| author | 7 authors with fore names | same 7, same order and fore names | same |
| title | as entry | identical (with final full stop) | identical |
| journal | Antimicrobial Agents and Chemotherapy | "Antimicrobial agents and chemotherapy" | same |
| year, volume, number | 2007, 51, 11 | 2007 Nov, 51, 11 | same |
| pages | 4098--4104 | 4098-104 | 4098-4104 |
| doi | 10.1128/AAC.01243-06 | same | 10.1128/aac.01243-06 |
| pmid, pmcid | 17846135, PMC2151442 | same | same |

## 3. vanderlee2007interaction: note (24 confirmed, 1 corrected)
Confirmed, each read in the saved page unless another source is named:
- Design: "This was an open-label, multiple-dose, two-arm, two-sequence, two-period, pharmacokinetic drug-drug
  interaction study in 26 healthy subjects." and "A crossover design with a wash-out period of 16 days was chosen"
  (Materials and Methods). "Pharmacokinetic parameters were calculated for 23 evaluable subjects." (Results).
- Address and read date: sidecar gives https://pmc.ncbi.nlm.nih.gov/articles/PMC2151442/, requested
  2026-11-25T21:17:11Z. sha256 of the .html recomputed: 21b4a808...53ee79f, as in the note.
- No print page numbers were seen in the text (not checked exhaustively against the html).
- PubMed and Europe PMC agree on every field; Europe PMC lower-cases the DOI; electronic publication 2007-09-10
  in both; issue dated 2007 Nov in both; page line "Issue date 2007 Nov".
- Europe PMC: isOpenAccess "N", licence absent.
- Ruling C9 cites it for the binding sentence and calls it "an assertion and not a measurement"
  (docs/item37_rulings_draft_2026-11-13.md).
- Discussion, verbatim: "paroxetine (95% [summary of characteristics; CBG-MEB]), amprenavir (90% [summary of
  characteristics; EMEA]) and ritonavir (98 to 99% [summary of characteristics; EMEA]) are all highly bound to the
  same plasma proteins (alpha-1 acid glycoprotein and albumin)". The three percentages and the quoted fragment hold.
- Results, verbatim: "The free fraction (unbound paroxetine divided by total of unbound and bound paroxetine
  concentration) was increased in all subjects after the addition of fosamprenavir-ritonavir to paroxetine. The median
  (interquartile range) increase was 30% (18 to 42%)". Both fragments hold.
- Abstract (page, PubMed and Europe PMC): "a median (interquartile range) increase of 30% (18 to 42%)". Holds.
- Relative change at the maximum concentration: "Both the free (i.e., unbound) and the total maximum concentration
  of paroxetine were analyzed" and "We chose to determine maximum concentrations of the unbound paroxetine"
  (Materials and Methods). 18 to 42% is an interquartile range.
- Method, verbatim: "determined via equilibrium dialysis using a Dianorm equilibrium dialyzer system"; "dialysis
  membranes with a molecular weight cutoff of 5,000"; "dialyzed against a buffer solution (pH 7.4) containing
  potassium biphosphate (1.9 g/liter), disodium phosphate (8.1 g/liter), sodium chloride (4.1 g/liter), and dextran
  (molecular weight, 64,000 to 76,000; 30 g/liter) for 4 h". All three quoted fragments hold.
- No dialysis temperature: neither "°C" nor "temperature" occurs anywhere in the page text.
- Absolute unbound fraction: the prose of the page gives none that this check found (searched "percent free",
  "% free", "unbound", "free fraction"); the note's statement that it was not extracted stands.

Corrected:
- **C1.** The note puts `"Copyright (c) 2007, American Society for Microbiology"` in quotation marks. The page reads
  "Copyright © 2007, American Society for Microbiology". Inside quotation marks the sign should be the page's
  (`\textcopyright` or ©), or the note should say the sign is transliterated.

## 4. kariv2001development: fields (9 of 9 confirmed)
| field | entry | PubMed | Europe PMC |
|---|---|---|---|
| author | Kariv, I.; Cao, H.; Oldenburg, K. R. | Kariv I, Cao H, Oldenburg KR (initials only) | same |
| title | as entry | identical (with final full stop) | identical |
| journal | Journal of Pharmaceutical Sciences | "Journal of pharmaceutical sciences" | same |
| year, volume, number | 2001, 90, 5 | 2001 May, 90, 5 | same |
| pages | 580--587 | 580-87 | 580-587 |
| doi | 10.1002/1520-6017(200105)90:5<580::aid-jps1014>3.0.co;2-4 | same | same |
| pmid | 11288102 | same; no PMCID | pmcid absent |

## 5. kariv2001development: note (8 confirmed, 1 corrected, 1 not found)
Confirmed:
- Abstract only, closed: Europe PMC pmcid absent, inEPMC "N", inPMC "N", isOpenAccess "N", hasPDF "N".
- C9: "**To request:** Kariv et al. 2001 (PMID 11288102), equilibrium dialysis of paroxetine in plasma, full text
  closed" (docs/item37_rulings_draft_2026-11-13.md).
- PubMed and Europe PMC agree on every field; both give initials only.
- 96-well plate, three drugs: "The present paper demonstrates successful development of a 96-well format equilibrium
  dialysis plate." (abstract).
- Both quoted sentences are verbatim in the abstract, identical in PubMed and Europe PMC.
- The abstract gives no unbound fraction, concentration, temperature or n for paroxetine.

Corrected:
- **C2.** "A 96-well equilibrium dialysis plate (DuPont Pharmaceuticals)" reads as if the abstract names DuPont as
  the plate's source. The abstract does not name DuPont. It is the first author's affiliation in the PubMed record:
  "Leads Discovery Department, Dupont Pharmaceuticals Company, Rt. 141 & Henry Clay Road, Wilmington, Delaware 19880,
  USA." The note should say "authors' affiliation, from the PubMed record".

Not found:
- **N1.** "Whole plasma": the abstract says "compound binding to plasma proteins" and "Plasma protein binding of three
  drugs"; the word "whole" and the species are not in it (the MeSH terms include "Humans", which is the indexer's,
  not the authors'). The note already marks the inference "not checked"; "Whole" has no quotation behind it and
  should be "Plasma".

## 6. Other
- Both are journal articles (PubMed "Journal Article"; van der Lee also "Clinical Trial"), not preprints.
- No text addressed to an AI assistant was seen in the saved page or the two Europe PMC records.
- No refusal was met; no licence was verified beyond what the note already states.
- Attribution: bibliographic data from PubMed; https://doi.org/10.1128/AAC.01243-06 and
  https://doi.org/10.1002/1520-6017(200105)90:5<580::aid-jps1014>3.0.co;2-4
