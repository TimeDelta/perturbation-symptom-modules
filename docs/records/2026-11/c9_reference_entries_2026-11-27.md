# Reference entries for ruling C9: what was checked (27 November 2026, on Fable)

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). Scratch copy: `measurement_error_pass/reference_entries.md`. The
> bibliography pass for the two papers ruling C9 of item 37 cites (van der Lee et al. 2007, Kariv et al. 2001). Model:
> Fable 5.2 (its title and log). Finished (log step 5, "Pass complete").
>
> Not filed: its proposed entries, `reference_entries_proposed.bib`. Both entries are on `main` in
> `docs/references.bib` (`vanderlee2007interaction`, `kariv2001development`, commit `7d3819aa` of 27 November 2026),
> in the form the check corrected (the copyright sign in van der Lee's note; DuPont and "whole" plasma in Kariv's).
>
> Independent check: `c9_reference_entries_2026-11-27.check.md` (Fable): 54 claims, 51 confirmed, 2 corrected, 1 not
> found. The saved Europe PMC records of both passes (`pages/`, `check_pages/`) are listed in
> `c9_reference_entries_2026-11-27_pages_manifest.tsv`; the saved PMC page they cite under
> `paroxetine_carrier_pass/pages/` belongs to another pass and is not filed here. Scratch-relative names name the
> session's working copy; the logs are filed as `c9_reference_entries_2026-11-27.progress.md` and
> `c9_reference_entries_2026-11-27.check.progress.md`.

Proposed entries: `reference_entries_proposed.bib` beside this file. docs/references.bib was not edited.

## 1. Neither paper is already in docs/references.bib
`grep -n -E '17846135|11288102|van der Lee|Kariv|vanderlee|kariv' docs/references.bib` returned nothing. The keys
`vanderlee2007interaction` and `kariv2001development` are free; they follow the file's style (`vanbennekum2001biochemical`,
`kaye1989review`). In the repository the two PMIDs occur only in docs/item37_rulings_draft_2026-11-13.md.

## 2. PubMed against Europe PMC
PubMed: connector `get_article_metadata` for both PMIDs, 27 November 2026. Europe PMC: REST core record, read with
experiments/read_public_page.py, saved as `pages/1e61e09da39a326b.txt` (17846135) and `pages/adfb76962bd5a793.txt` (11288102).

| field | van der Lee 2007, PubMed | Europe PMC | Kariv 2001, PubMed | Europe PMC |
|---|---|---|---|---|
| authors | 7, van der Lee MJ ... Burger DM | same 7, same fore names | Kariv I, Cao H, Oldenburg KR | same |
| title | identical | identical | identical | identical |
| journal | Antimicrob Agents Chemother | same | J Pharm Sci | same |
| year, volume, issue | 2007 Nov, 51, 11 | same | 2001 May, 90, 5 | same |
| pages | 4098-104 | 4098-4104 | 580-87 | 580-587 |
| DOI | 10.1128/AAC.01243-06 | 10.1128/aac.01243-06 | 10.1002/1520-6017(200105)90:5<580::aid-jps1014>3.0.co;2-4 | same |
| PMCID | PMC2151442 | PMC2151442 | none | none |
| abstract | identical apart from sub/superscript markup | | identical | |

Discrepancies: none of substance. Europe PMC lower-cases the first DOI (DOIs are case-insensitive) and PubMed abbreviates
the last page. Both records give Kariv's authors by initials only, so the entry does too.

## 3. van der Lee 2007: quotations checked in the saved full text
Saved page `.../paroxetine_carrier_pass/pages/21b4a80830e6e67d.html` (sha256 recomputed, matches its sidecar; fetched
2026-11-25T21:17:11Z from https://pmc.ncbi.nlm.nih.gov/articles/PMC2151442/), text in `.html.txt`. The PMC page has no
print page numbers, so each quotation is placed by section.
- Discussion, verbatim: "The first and most likely explanation (displacement of protein binding) is possible because
  paroxetine (95% [summary of characteristics; CBG-MEB]), amprenavir (90% [summary of characteristics; EMEA]) and
  ritonavir (98 to 99% [summary of characteristics; EMEA]) are all highly bound to the same plasma proteins (alpha-1
  acid glycoprotein and albumin)." The quoted fragment is found once, exactly as the ruling has it.
- Results, verbatim: "The free fraction (unbound paroxetine divided by total of unbound and bound paroxetine
  concentration) was increased in all subjects after the addition of fosamprenavir-ritonavir to paroxetine. The median
  (interquartile range) increase was 30% (18 to 42%)". Abstract: "The free fraction of paroxetine showed a median
  (interquartile range) increase of 30% (18 to 42%) after the addition of fosamprenavir-ritonavir."
- Note for the ruling's wording: 18 to 42% is an interquartile range, not a range or confidence interval, and the
  30% is a relative increase in the free fraction, measured at the maximum concentration ("We chose to determine
  maximum concentrations of the unbound paroxetine", Materials and Methods).
- Method, Materials and Methods, verbatim: "The percentage of unbound paroxetine in human plasma samples was determined
  via equilibrium dialysis using a Dianorm equilibrium dialyzer system."; "dialysis membranes with a molecular weight
  cutoff of 5,000"; dialyzed against "a buffer solution (pH 7.4)" with dextran "for 4 h". No temperature found in that
  passage. The ruling's "by equilibrium dialysis of volunteers' plasma" holds.
- Copyright line on the page: "Copyright © 2007, American Society for Microbiology". Europe PMC: isOpenAccess N,
  no licence. No licence was verified beyond these two statements; the entry quotes short passages only.
- No text addressed to an AI assistant was seen in the passages read.

## 4. Kariv 2001: abstract only
Not in PMC or Europe PMC full text (inEPMC N, isOpenAccess N). No full text was sought beyond that; C9 already lists
it as "To request". The two abstract sentences in the note are verbatim and identical in PubMed and Europe PMC. The
statement that the paper will not name a binding protein is an inference from "plasma", with no quotation behind it,
and is marked "not checked" in the note.

## 5. Not done
- No Crossref or publisher check (the convention asks for PubMed and Europe PMC only).
- The absolute unbound fraction of paroxetine in van der Lee 2007 was not looked for.
- Peer review: both are journal articles in peer-reviewed journals (PubMed type "Journal Article"); neither is a preprint.
